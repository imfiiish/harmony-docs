---
title: "HDR Vivid Video Recording"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdr-vivid-video-recorder
fileName: hdr-vivid-video-recorder
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > HDR Vivid Capabilities"
updated: "2026-12-02 11:47:58"
---
# HDR Vivid Video Recording

You can call the native APIs of this module to support HDR Vivid video recording.

The main process of video recording is as follows: camera capture, encoding, and multiplexing into MP4 files.

#### Encoding an HDR Vivid Video

The application creates an H.265 encoder and configures the profile (main 10) for the camera feed from the bottom surface buffer of HDR Vivid. The encoder then processes the surface buffer encoding to generate the corresponding video streams.

HDR Vivid video encoding is supported only in surface mode.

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
  #include <multimedia/player_framework/native_avcodec_videoencoder.h>
  #include <multimedia/player_framework/native_avcapability.h>
  #include <multimedia/player_framework/native_avcodec_base.h>
  #include <multimedia/player_framework/native_avformat.h>
  #include <multimedia/player_framework/native_avbuffer.h>
  #include <fstream>
  ```
2. Create an encoder instance.
  You can create an encoder by name or MIME type. In the code snippet below, the following variables are used:
  - videoEnc: pointer to the video encoder instance.
  - OH_AVCODEC_MIMETYPE_VIDEO_HEVC: HEVC video codec.
  ```
  // Create an H.265 encoder by MIME type.
  OH_AVCodec *videoEnc = OH_VideoEncoder_CreateByMime(OH_AVCODEC_MIMETYPE_VIDEO_HEVC);
  ```
3. Configure the asynchronous callback function.
  Add the header files.
  ```
  #include <condition_variable>
  #include <queue>
  #include <mutex>
  ```
  ```
  struct CodecBufferInfo {
      uint32_t bufferIndex = 0;
      OH_AVBuffer *buffer = nullptr;
      uint8_t *bufferAddr = nullptr;
      OH_AVCodecBufferAttr attr = {0, 0, 0, AVCODEC_BUFFER_FLAGS_NONE};
  };
  std::mutex outputMutex_;
  std::condition_variable outputCond_;
  std::queue<CodecBufferInfo> outputBufferInfoQueue_;
  
  // Set the OH_AVCodecOnNewOutputBuffer callback function, which is used to send an encoded frame to the output queue.
  void OnNewOutputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData) {
      (void)codec;
      std::unique_lock<std::mutex> lock(outputMutex_);
      outputBufferInfoQueue_.emplace(index, buffer);
      outputCond_.notify_all();
  }
  ```
  For details, see "Step 3: Call OH_VideoEncoder_RegisterCallback() to set the callback functions" in [Video Encoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#surface-mode).
4. Configure the encoder.
  (Optional) Configure the video frame width, video frame height, and video color format.
  ```
  // (Mandatory) Set the encoding profile to main 10.
  int32_t profile = static_cast<int32_t>(HEVC_PROFILE_MAIN_10);
  // Configure the video primary color.
  int32_t primary = static_cast<int32_t>(OH_ColorPrimary::COLOR_PRIMARY_BT2020);
  // Configure the transfer characteristics.
  int32_t transfer = static_cast<int32_t>(OH_TransferCharacteristic::TRANSFER_CHARACTERISTIC_PQ);// PQ or HLG.
  // Configure the maximum matrix coefficient.
  int32_t matrix = static_cast<int32_t>(OH_MatrixCoefficient::MATRIX_COEFFICIENT_BT2020_CL);
  // Configure the key frame interval, in milliseconds.
  int32_t iFrameInterval = 100;
  
  OH_AVFormat *format = OH_AVFormat_Create();
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_PROFILE, profile);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_COLOR_PRIMARIES, primary);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_TRANSFER_CHARACTERISTICS, transfer);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_MATRIX_COEFFICIENTS, matrix);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_I_FRAME_INTERVAL, iFrameInterval);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_RANGE_FLAG, 1);
  // Configure the encoder.
  int32_t ret = OH_VideoEncoder_Configure(videoEnc, format);
  if (ret != AV_ERR_OK) {
      // Handle exceptions.
  }
  OH_AVFormat_Destroy(format);
  ```
5. Obtain the surface and set it for the camera.
  For details, see "Step 6: Obtain the surface" in [Video Encoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#surface-mode).
6. Call **OH_VideoEncoder_Start()** to start the encoder.
  For details, see "Step 8: Call OH_VideoEncoder_Start() to start the encoder" in [Video Encoding in Surface Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/video-encoding#surface-mode).

#### Multiplexing an HDR Vivid Video

You can multiplex HDR Vivid streams into a file by calling a muxer. Set the stream format to HEVC, and specify the width, height, and isHDRVivid information. Obtain color information from the encoding information, and set this color information appropriately in the muxer.

#### Linking the Dynamic Libraries in the CMake Script

```
target_link_libraries(sample PUBLIC libnative_media_avmuxer.so)
target_link_libraries(sample PUBLIC libnative_media_core.so)
```

The word **sample** in the preceding code snippet is only an example. Use the actual project directory name.

#### How to Develop

1. Add the header files.
  ```
  #include <multimedia/player_framework/native_avmuxer.h>
  #include <multimedia/player_framework/native_avcodec_base.h>
  #include <multimedia/player_framework/native_avformat.h>
  #include <multimedia/player_framework/native_avbuffer.h>
  #include <fcntl.h>
  ```
2. Call **OH_AVMuxer_Create()** to create an **OH_AVMuxer** instance.
  ```
  // Set the multiplexing format to MP4.
  OH_AVOutputFormat outputFormat = AV_OUTPUT_FORMAT_MPEG_4;
  // Create an FD in read/write mode.
  int32_t fd = open("test.mp4", O_CREAT | O_RDWR | O_TRUNC, S_IRUSR | S_IWUSR);
  OH_AVMuxer *muxer = OH_AVMuxer_Create(fd, outputFormat);
  ```
3. Add a video track and set the type to HDR Vivid.
  ```
  int videoTrackId = -1;
  uint8_t *buffer = ...; // Encoding configuration data. If there is no configuration data, leave the parameter unspecified.
  size_t size = ...;  // Length of the encoding configuration data. Set this parameter based on project requirements.
  
  OH_AVFormat *formatVideo = OH_AVFormat_Create();
  OH_AVFormat_SetStringValue(formatVideo, OH_MD_KEY_CODEC_MIME, OH_AVCODEC_MIMETYPE_VIDEO_HEVC); // Mandatory.
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_WIDTH, 1280); // Mandatory.
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_HEIGHT, 720); // Mandatory.
  // (Optional) This parameter is mandatory for HDR Vivid video multiplexing. Specify the video type as HDR Vivid.
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_VIDEO_IS_HDR_VIVID, 1);
  // (Optional. The muxer automatically parses the encoded stream XPS.) Set the color information.
  // The information can also be obtained from the encoder by calling OH_VideoEncoder_GetOutputDescription(OH_AVCodec *codec).
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_RANGE_FLAG, 1);
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_COLOR_PRIMARIES, OH_ColorPrimary::COLOR_PRIMARY_BT2020);
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_TRANSFER_CHARACTERISTICS, OH_TransferCharacteristic::TRANSFER_CHARACTERISTIC_PQ); // PQ or HLG.
  OH_AVFormat_SetIntValue(formatVideo, OH_MD_KEY_MATRIX_COEFFICIENTS, OH_MatrixCoefficient::MATRIX_COEFFICIENT_BT2020_CL);
  
  ret = OH_AVMuxer_AddTrack(muxer, &videoTrackId, formatVideo);
  if (ret != AV_ERR_OK || videoTrackId < 0) {
      // Failure to add the video track.
  }
  OH_AVFormat_Destroy(formatVideo); // Destroy the format.
  ```

#### Processing Video Frame Data

1. Write multiplexed data.
  ```
  // Data can be written only after Start() is called.
  int trackId = videoTrackId; // Select the track to be written.
  // Obtain the callback function OnNewOutputBuffer and save it to the frame buffer of the output queue.
  CodecBufferInfo bufferInfo = outputBufferInfoQueue_.front();
  outputBufferInfoQueue_.pop();
  ret = OH_AVMuxer_WriteSampleBuffer(muxer, trackId, bufferInfo.buffer);
  if (ret != AV_ERR_OK) {
      // Handle exceptions.
  }
  ```
2. Call **OH_VideoEncoder_FreeOutputBuffer()** to release the encoded frames.
  ```
  // Free the output buffer. index is the index of the buffer.
  ret = OH_VideoEncoder_FreeOutputBuffer(videoEnc, bufferInfo.bufferIndex);
  if (ret != AV_ERR_OK) {
      // Handle exceptions.
  }
  ```
