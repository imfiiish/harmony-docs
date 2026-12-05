---
title: "HDR Vivid Video Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-player
fileName: hdr-vivid-video-player
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > HDR Vivid Capabilities"
updated: "2026-12-02 11:47:52"
---
# HDR Vivid Video Playback

You can call the native APIs of this module to support HDR Vivid video playback.

The main process of video playback is as follows: demultiplexing, decoding, displaying, and playing video files.

#### Parsing an HDR Vivid Video

Check whether a video is an HDR Vivid video by parsing the video file. If the video source is an HDR Vivid video, related information, such as metadata and color information, can be parsed.

#### Linking the Dynamic Libraries in the CMake Script

```
target_link_libraries(sample PUBLIC libnative_media_codecbase.so)
target_link_libraries(sample PUBLIC libnative_media_avdemuxer.so)
target_link_libraries(sample PUBLIC libnative_media_avsource.so)
target_link_libraries(sample PUBLIC libnative_media_core.so)
```

The word **sample** in the preceding code snippet is only an example. Use the actual project directory name.

#### How to Develop

1. Add the header files.
  ```
  #include <multimedia/player_framework/native_avdemuxer.h>
  #include <multimedia/player_framework/native_avsource.h>
  #include <multimedia/player_framework/native_avcodec_base.h>
  #include <multimedia/player_framework/native_avformat.h>
  #include <multimedia/player_framework/native_avbuffer.h>
  #include <fcntl.h>
  #include <sys/stat.h>
  #include <string>
  ```
2. Configure the file parser.
  ```
  // Create the FD. You must have the read permission on the file instance to open the file. (filePath indicates the path of the file to be demultiplexed. The file must exist.)
  std::string filePath = "test.mp4";
  int fd = open(filePath.c_str(), O_RDONLY);
  struct stat fileStatus {};
  // Obtain the file size.
  size_t fileSize = 0;
  if (stat(filePath.c_str(), &fileStatus) == 0) {
     fileSize = static_cast<size_t>(fileStatus.st_size);
  } else {
      printf("get stat failed");
      return;
  }
  // Create a source instance for the resource file specified by the FD.
  OH_AVSource *source = OH_AVSource_CreateWithFD(fd, 0, fileSize);
  if (source == nullptr) {
     printf("create source failed");
     return;
  }
  ```
3. Obtain the video track information and query the HDR type of a file.
  ```
  int32_t trackCount = 0;
  uint32_t audioTrackIndex = 0;
  uint32_t videoTrackIndex = 0;
  int32_t trackType;
  ```
  ```
  // Obtain the number of tracks from the file source information.
  OH_AVFormat *sourceFormat = OH_AVSource_GetSourceFormat(source);
  if (sourceFormat == nullptr) {
     printf("get source format failed");
     return;
  }
  bool getTrackRet = OH_AVFormat_GetIntValue(sourceFormat, OH_MD_KEY_TRACK_COUNT, &trackCount);
  if (!getTrackRet) {
      // Handle exceptions.
  }
  OH_AVFormat_Destroy(sourceFormat);
  for (uint32_t index = 0; index < (static_cast<int32_t>(trackCount)); index++) {
     // Obtain the track format.
     OH_AVFormat *format = OH_AVSource_GetTrackFormat(source, index);
     if (format == nullptr) {
        printf("get track format failed");
        return;
     }
     // Determine the track type.
     static_cast<OH_MediaType>(trackType) == OH_MediaType::MEDIA_TYPE_AUD ? audioTrackIndex = index : videoTrackIndex = index;
     // Check whether the video file is an HDR Vivid video.
     int32_t isHDRVivid = 0;
     bool getHdrRet = OH_AVFormat_GetIntValue(format, OH_MD_KEY_VIDEO_IS_HDR_VIVID, &isHDRVivid);
     if (getHdrRet == false || isHDRVivid == 0) {
        printf("is not HDRVivid ");
        return;
     }
     OH_AVFormat_Destroy(format); // Destroy the format.
  }
  ```

#### Decoding an HDR Vivid Video

The application creates an H.265 decoder and configures the width, height, and format information. The decoder parses the streams and generates the corresponding video frame data and metadata.

Currently, the surface output and buffer output are supported.

The two differ slightly in the API calling modes:

- In surface mode, the application must call **OH_VideoDecoder_SetSurface** to set an OHNativeWindow before the decoder is ready.
- In buffer mode, the application can call **OH_AVBuffer_GetNativeBuffer** to convert the buffer to a native buffer, and then call **OH_NativeBuffer_GetMetadataValue** to obtain the metadata.

#### Linking the Dynamic Libraries in the CMake Script

```
target_link_libraries(sample PUBLIC libnative_media_codecbase.so)
target_link_libraries(sample PUBLIC libnative_media_core.so)
target_link_libraries(sample PUBLIC libnative_media_vdec.so)
```

The word **sample** in the preceding code snippet is only an example. Use the actual project directory name.

#### Defining the Basic Structure

The sample code provided in this section adheres to the C++17 standard and is for reference only. You can define your own buffer objects by referring to it.

1. Add the header files.
  ```
  #include <condition_variable>
  #include <memory>
  #include <mutex>
  #include <queue>
  #include <shared_mutex>
  #include <multimedia/player_framework/native_avcodec_videodecoder.h>
  #include <multimedia/player_framework/native_avcapability.h>
  #include <multimedia/player_framework/native_avcodec_base.h>
  #include <multimedia/player_framework/native_avformat.h>
  #include <multimedia/player_framework/native_avbuffer.h>
  #include <fstream>
  ```
2. Define the information about the decoder callback buffer.
  ```
  struct CodecBufferInfo {
      CodecBufferInfo(uint32_t index, OH_AVBuffer *buffer): index(index), buffer(buffer), isValid(true) {}
      // Callback buffer.
      OH_AVBuffer *buffer = nullptr;
      // Index of the callback buffer.
      uint32_t index = 0;
      // Check whether the current buffer information is valid.
      bool isValid = true;
  };
  ```
3. Define the input and output queue for decoding.
  ```
  class CodecBufferQueue {
  public:
      // Pass the callback buffer information to the queue.
      void Enqueue(const std::shared_ptr<CodecBufferInfo> bufferInfo)
      {
          std::unique_lock<std::mutex> lock(mutex_);
          bufferQueue_.push(bufferInfo);
          cond_.notify_all();
      }
  
      // Obtain the information about the callback buffer.
      std::shared_ptr<CodecBufferInfo> Dequeue(int32_t timeoutMs = 1000)
      {
          std::unique_lock<std::mutex> lock(mutex_);
          (void)cond_.wait_for(lock, std::chrono::milliseconds(timeoutMs), [this]() { return !bufferQueue_.empty(); });
          if (bufferQueue_.empty()) {
              return nullptr;
          }
          std::shared_ptr<CodecBufferInfo> bufferInfo = bufferQueue_.front();
          bufferQueue_.pop();
          return bufferInfo;
      }
  
      // Clear the queue. The previous callback buffer becomes unavailable.
      void Flush()
      {
          std::unique_lock<std::mutex> lock(mutex_);
          while (!bufferQueue_.empty()) {
              std::shared_ptr<CodecBufferInfo> bufferInfo = bufferQueue_.front();
              // After the flush, stop, reset, and destroy operations are performed, the previous callback buffer information is invalid.
              bufferInfo->isValid = false;
              bufferQueue_.pop();
          }
      }
  
  private:
      std::mutex mutex_;
      std::condition_variable cond_;
      std::queue<std::shared_ptr<CodecBufferInfo>> bufferQueue_;
  };
  ```
4. Define global variables.
  These global variables are for reference only. They can be encapsulated into an object based on service requirements.
  ```
  // Pointer to the decoder instance.
  OH_AVCodec *videoDec = nullptr;
  // Decoder synchronization lock.
  std::shared_mutex codecMutex;
  // Decoder input queue.
  CodecBufferQueue inQueue;
  // Decoder output queue.
  CodecBufferQueue outQueue;
  ```

#### How to Develop

**Surface Mode**

1. Create an H.265 decoder instance.
  You can create a decoder by name or MIME type. In the code snippet below, the following variables are used:
  - videoDec: pointer to the video decoder instance.
  - OH_AVCODEC_MIMETYPE_VIDEO_HEVC: HEVC video codec.
  ```
  // Create an H.265 decoder by MIME type.
  OH_AVCodec *videoDec = OH_VideoDecoder_CreateByMime(OH_AVCODEC_MIMETYPE_VIDEO_HEVC);
  ```
2. Configure the asynchronous callback function.
  ```
  // Implement the OH_AVCodecOnNeedInputBuffer callback function.
  static void OnNeedInputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData)
  {
      // The data buffer of the input frame and its index are sent to inQueue.
      (void)codec;
      (void)userData;
      inQueue.Enqueue(std::make_shared<CodecBufferInfo>(index, buffer));
  }
  ```
  For details, see "Step 3: Call OH_VideoDecoder_RegisterCallback() to set the callback functions" in [Video Decoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode).
3. Configure the decoder.
  For details, see "Step 5: Call OH_VideoDecoder_Configure() to configure the decoder" in [Video Decoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode).
4. Set the surface.
  For details, see "Step 6: Set the surface" in [Video Decoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode).
5. Call **OH_VideoDecoder_Start()** to start the decoder.
  For details, see "Step 8: Call OH_VideoDecoder_Start() to start the decoder" in [Video Decoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#surface-mode).

**Buffer Mode**

1. Create an H.265 decoder instance.
  You can create a decoder by name or MIME type. In the code snippet below, the following variables are used:
  - videoDec: pointer to the video decoder instance.
  - OH_AVCODEC_MIMETYPE_VIDEO_HEVC: HEVC video codec.
  ```
  // Create an H.265 decoder by MIME type.
  OH_AVCodec *videoDec = OH_VideoDecoder_CreateByMime(OH_AVCODEC_MIMETYPE_VIDEO_HEVC);
  ```
2. Configure the asynchronous callback function.
  ```
  // Implement the OH_AVCodecOnNeedInputBuffer callback function.
  static void OnNeedInputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData)
  {
      // The data buffer of the input frame and its index are sent to inQueue.
      (void)codec;
      (void)userData;
      inQueue.Enqueue(std::make_shared<CodecBufferInfo>(index, buffer));
  }
  
  // Implement the OH_AVCodecOnNewOutputBuffer callback function.
  static void OnNewOutputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData)
  {
      // The data buffer of the finished frame and its index are sent to outQueue.
      (void)userData;
      outQueue.Enqueue(std::make_shared<CodecBufferInfo>(index, buffer));
  }
  ```
  For details, see "Step 3: Call OH_VideoDecoder_RegisterCallback() to set the callback functions" in [Video Decoding in Buffer Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#buffer-mode).
3. Configure the decoder.
  For details, see "Step 5: Call OH_VideoDecoder_Configure() to configure the decoder" in [Video Decoding in Buffer Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#buffer-mode).
4. Call **OH_VideoDecoder_Start()** to start the decoder.
  For details, see "Step 7: Call OH_VideoDecoder_Start() to start the decoder" in [Video Decoding in Buffer Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding#buffer-mode).
5. Obtain the metadata.
  Linking the Dynamic Libraries in the CMake Script
  ```
  target_link_libraries(sample PUBLIC libnative_buffer.so)
  ```
  Add the header files.
  ```
  #include <string.h>
  #include <native_buffer/native_buffer.h>
  ```
  The sample code is as follows:
  ```
  // Size of the metadata.
  int32_t size = 0;
  // Pointer to the metadata instance.
  uint8_t *metadata = nullptr;
  // Container of the metadata.
  std::vector<uint8_t> meta;
  
  // Obtain the callback function OnNewOutputBuffer and save it to the frame buffer of the output queue.
  std::shared_ptr<CodecBufferInfo> bufferInfo = outQueue.Dequeue();
  std::shared_lock<std::shared_mutex> lock(codecMutex);
  if (bufferInfo == nullptr || !bufferInfo->isValid) {
      // Handle exceptions.
  }
  // Obtain the OH_NativeBuffer pointer instance.
  OH_NativeBuffer *nativeBuffer = OH_AVBuffer_GetNativeBuffer(bufferInfo.buffer);
  if (nativeBuffer != nullptr){
      // Obtain the static metadata.
      if (OH_NativeBuffer_GetMetadataValue(nativeBuffer, OH_HDR_STATIC_METADATA, &size, &metadata) != 0){
          // Handle exceptions.
      } else {
          meta.resize(size);
          memcpy(&meta[0], metadata, size);
          delete[] metadata;
          metadata = nullptr;
      }
      // Obtain the dynamic metadata.
      if (OH_NativeBuffer_GetMetadataValue(nativeBuffer, OH_HDR_DYNAMIC_METADATA, &size, &metadata) != 0){
          // Handle exceptions.
      } else {
          meta.resize(size);
          memcpy(&meta[0], metadata, size);
          delete[] metadata;
          metadata = nullptr;
      }
  }
  // Destroy the native buffer.
  if (nativeBuffer != nullptr) {
      OH_NativeBuffer_Unreference(nativeBuffer);
      nativeBuffer = nullptr;
  }
  ```

#### Processing Video Frame Data

1. Demultiplex packets and obtain frame data cyclically.
  ```
  bool videoIsEnd = false;
  // Create a demuxer for the resource instance.
  OH_AVDemuxer *demuxer = OH_AVDemuxer_CreateWithSource(source);
  // Obtain the callback function OnNeedInputBuffer and save it to the frame buffer of the input queue.
  std::shared_ptr<CodecBufferInfo> bufferInfo = inQueue.Dequeue();
  std::shared_lock<std::shared_mutex> lock(codecMutex);
  if (bufferInfo == nullptr || !bufferInfo->isValid) {
      // Handle exceptions.
  }
  // Demultiplex frame data.
  int32_t ret = OH_AVDemuxer_ReadSampleBuffer(demuxer, videoTrackIndex, bufferInfo->buffer);
  if (ret == AV_ERR_OK) {
     // Obtain and process the video frame data in the buffer.
      OH_AVCodecBufferAttr info;
      OH_AVErrCode getBufferRet = OH_AVBuffer_GetBufferAttr(bufferInfo->buffer, &info);
      if (getBufferRet != AV_ERR_OK) {
          // Handle exceptions.
      }
      if (info.flags == OH_AVCodecBufferFlags::AVCODEC_BUFFER_FLAGS_EOS) {
          videoIsEnd = true;
      }
  }
  ```
2. Send the demultiplexed video frame data to the input buffer for decoding.
  ```
  // Send the data to the input buffer for decoding. index is the index of the buffer.
  ret = OH_VideoDecoder_PushInputBuffer(videoDec, bufferInfo->index);
  if (ret != AV_ERR_OK) {
     // Handle exceptions.
  }
  ```
  For details about the subsequent steps, see [Video Decoding](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-decoding).
