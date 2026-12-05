---
title: "Audio Vivid Decoding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audiovivid-audiodecoder
fileName: audiovivid-audiodecoder
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > Audio Vivid Capabilities"
updated: "2026-12-02 11:48:02"
---
# Audio Vivid Decoding

After obtaining the demultiplexed data, send the data to the decoder, and use the decoder to obtain the PCM data and metadata. For details about the APIs, see [AudioDecoder API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/avcodec-module).

The following table lists the specifications supported in Audio Vivid decoding.

| Item | Range |
| --- | --- |
| Sampling Rate | 32000, 44100, 48000, 96000, 192000 |
| Bit Rate Range | 16000~3075000 |
| Audio Channel Count | 1~16 |
| Bit Depth | S16, S24 |

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(sample PUBLIC
libnative_media_codecbase.so libnative_media_core.so
libnative_media_acodec.so libnative_media_avdemuxer.so libnative_media_avsource.so
)
```

#### Adding Header Files

```
// Demuxer header file
#include "multimedia/player_framework/native_avdemuxer.h"
#include <string>

// Struct about the demuxer and decoder
struct AudioSampleInfo {
std::string audioCodecMime = "";
int32_t audioSampleFormat = 0;
int32_t audioSampleRate = 0;
int32_t audioChannelCount = 0;
int64_t audioChannelLayout = 0;
uint8_t audioCodecConfig[100] = {0};
size_t audioCodecSize = 0;
};

AudioSampleInfo  info;
```

#### Defining Related Instances

**Define CodecBufferInfo.**

Define the properties of the decoded stream, which is used to multiplex the stream data transferred to the player.

```
struct CodecBufferInfo {
    uint32_t bufferIndex = 0;
    uintptr_t *buffer = nullptr;
    uint8_t *bufferAddr = nullptr;
    OH_AVCodecBufferAttr attr = {0, 0, 0, AVCODEC_BUFFER_FLAGS_NONE};

    CodecBufferInfo(uint8_t *addr) : bufferAddr(addr){};
    CodecBufferInfo(uint8_t *addr, int32_t bufferSize)
        : bufferAddr(addr), attr({0, bufferSize, 0, AVCODEC_BUFFER_FLAGS_NONE}){};
    CodecBufferInfo(uint32_t argBufferIndex, OH_AVMemory *argBuffer, OH_AVCodecBufferAttr argAttr)
        : bufferIndex(argBufferIndex), buffer(reinterpret_cast<uintptr_t *>(argBuffer)), attr(argAttr){};
    CodecBufferInfo(uint32_t argBufferIndex, OH_AVMemory *argBuffer)
        : bufferIndex(argBufferIndex), buffer(reinterpret_cast<uintptr_t *>(argBuffer)){};
    CodecBufferInfo(uint32_t argBufferIndex, OH_AVBuffer *argBuffer)
        : bufferIndex(argBufferIndex), buffer(reinterpret_cast<uintptr_t *>(argBuffer)) {
        OH_AVBuffer_GetBufferAttr(argBuffer, &attr);
    };
};
```

**Define the decoding work queue.**

```
class CodecUserData {
public:
    SampleInfo *sampleInfo = nullptr;

    // Number of input frames.
    uint32_t inputFrameCount_ = 0;
    // Input queue lock, which prevents multiple threads from simultaneously operating the input queue.
    std::mutex inputMutex_;
    // Condition variable of the input thread. When the input queue is empty, the input thread is blocked.
    std::condition_variable inputCond_;
    // Input buffer queue, which stores the buffers provided by the codec for users to write input data.
    std::queue<CodecBufferInfo> inputBufferInfoQueue_;

    // Number of output frames.
    uint32_t outputFrameCount_ = 0;
    // Output queue lock, which prevents multiple threads from simultaneously operating the output queue.
    std::mutex outputMutex_;
    // Condition variable of the output thread. When the output queue is empty, the output thread is blocked.
    std::condition_variable outputCond_;
    std::mutex renderMutex_;
    std::condition_variable renderCond_;
    // Output buffer queue, which stores the buffers provided by the codec for users to store output data.
    std::queue<CodecBufferInfo> outputBufferInfoQueue_;

    std::shared_ptr<AudioDecoder> audioCodec_;
    std::queue<unsigned char> renderQueue_;

    void ClearQueue() {
        {
            std::unique_lock<std::mutex> lock(inputMutex_);
            auto emptyQueue = std::queue<CodecBufferInfo>();
            inputBufferInfoQueue_.swap(emptyQueue);
        }
        {
            std::unique_lock<std::mutex> lock(outputMutex_);
            auto emptyQueue = std::queue<CodecBufferInfo>();
            outputBufferInfoQueue_.swap(emptyQueue);
        }
    }
};
```

**Define the callback functions.**

```
class SampleCallback {
public:
    // Error callback function, which is called when an internal error occurs in the codec and returns the corresponding error code to the user.
    static void OnCodecError(OH_AVCodec *codec, int32_t errorCode, void *userData);
    // Parameter modification callback function, which is called when the codec parameters are modified and returns the new format parameter to the user.
    static void OnCodecFormatChange(OH_AVCodec *codec, OH_AVFormat *format, void *userData);
    // Input callback function, which is called when the codec requires input and returns the buffer for writing the input data and the corresponding index to the user.
    static void OnNeedInputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData);
    // Output callback function, which is called when the codec generates new output data and returns the buffer for storing the output data and the corresponding index to the user.
    static void OnNewOutputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData);
};
void SampleCallback::OnCodecError(OH_AVCodec *codec, int32_t errorCode, void *userData) {
    (void)codec;
    (void)errorCode;
    (void)userData;
}
void SampleCallback::OnCodecFormatChange(OH_AVCodec *codec, OH_AVFormat *format, void *userData) {
}
void SampleCallback::OnNeedInputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData) {
    if (userData == nullptr) {
        return;
    }
    (void)codec;
    CodecUserData *codecUserData = static_cast<CodecUserData *>(userData);
    std::unique_lock<std::mutex> lock(codecUserData->inputMutex_);
    // Place the input buffer in the input queue.
    codecUserData->inputBufferInfoQueue_.emplace(index, buffer);
    // Notify the input thread to start running.
    codecUserData->inputCond_.notify_all();
}

void SampleCallback::OnNewOutputBuffer(OH_AVCodec *codec, uint32_t index, OH_AVBuffer *buffer, void *userData) {
    if (userData == nullptr) {
        return;
    }
    (void)codec;
    CodecUserData *codecUserData = static_cast<CodecUserData *>(userData);
    std::unique_lock<std::mutex> lock(codecUserData->outputMutex_);
    // Place the output buffer in the output queue.
    codecUserData->outputBufferInfoQueue_.emplace(index, buffer);
    // Notify the output thread to start running.
    codecUserData->outputCond_.notify_all();
}
```

#### How to Develop

1. Create a decoder instance.
  ```
  // Create a decoder.
  OH_AVCodec * decoder = OH_AudioCodec_CreateByMime(info.audioCodecMime,false);
  
  // Set parameters.
  OH_AVFormat *format = OH_AVFormat_Create();
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUDIO_SAMPLE_FORMAT, SAMPLE_S16LE); // S24LE is also acceptable.
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUD_CHANNEL_COUNT, sampleInfo.audioChannelCount);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_AUD_SAMPLE_RATE, sampleInfo.audioSampleRate);
  OH_AVFormat_SetIntValue(format, OH_MD_KEY_AAC_IS_ADTS, 1);
  OH_AVFormat_SetLongValue(format, OH_MD_KEY_BITRATE, 96422); // Bit rate, which is for reference only. It can also be obtained during demultiplexing.
  OH_AVFormat_SetBuffer(format, OH_MD_KEY_CODEC_CONFIG, sampleInfo.audioCodecConfig, sampleInfo.audioCodecSize);
  bool res = OH_AVFormat_SetLongValue(format, OH_MD_KEY_CHANNEL_LAYOUT, sampleInfo.audioChannelLayout);
  ret = OH_AudioCodec_Configure(decoder, format);
  OH_AVFormat_Destroy(format);
  format = nullptr;
  
  // Set the callback functions, which are called by the system after the input and output buffers are prepared.
  int32_t ret = OH_AudioCodec_RegisterCallback(decoder,
      {SampleCallback::OnCodecError, SampleCallback::OnCodecFormatChange,
       SampleCallback::OnNeedInputBuffer, SampleCallback::OnNewOutputBuffer},codecUserData);
  // After the callback and parameter setting are complete, notify the system that the decoder is ready and the next step can continue.
  ret = OH_AudioCodec_Prepare(decoder)
  ```
2. Write audio to the decoder.
  ```
  int32_t PushInputData(CodecBufferInfo &info)
  {
      int32_t  ret = OH_AVBuffer_SetBufferAttr(reinterpret_cast<OH_AVBuffer *>(info.buffer), &info.attr);
      ret = OH_AudioCodec_PushInputBuffer(decoder, info.bufferIndex);
      return 0;
  }
  ```
3. Release the used output stream.
  ```
  int32_t AudioDecoder::FreeOutputData(uint32_t bufferIndex)
  {
      int32_t ret = 0;
      ret = OH_AudioCodec_FreeOutputBuffer(decoder, bufferIndex);
      return ret ;
  }
  ```
4. Implement the audio write thread.
  ```
  CodecUserData*audioDecContext_ = new CodecUserData;
  void AudioDecInputThread()
  {
      while (true) {
          if(!isStarted_){
             return;
          }
          std::unique_lock<std::mutex> lock(audioDecContext_->inputMutex_);
          // Block the input thread until the program execution ends, or the input queue is not empty.
          bool condRet = audioDecContext_->inputCond_.wait_for(
              lock, 5s, [this]() { return !isStarted_ || !audioDecContext_->inputBufferInfoQueue_.empty(); });
          if(!isStarted_ || audioDecContext_->inputBufferInfoQueue_.empty()){
             return;
          }
          // Obtain the input buffer.
          CodecBufferInfo bufferInfo = audioDecContext_->inputBufferInfoQueue_.front();
          audioDecContext_->inputBufferInfoQueue_.pop();
          audioDecContext_->inputFrameCount_++;
          lock.unlock();
          // Read a frame of data from the demuxer and write it to the input buffer.
          demuxer_->ReadSample(demuxer_->GetAudioTrackId(), reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer), bufferInfo.attr);
          int32_t ret = audioDecoder_->PushInputData(bufferInfo);
          if(ret != 0){
              return;
          }
          if(bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS){
              return;
          }
      }
      // StartRelease();
  }
  ```
5. Implement the audio decoding output thread.
  ```
  void AudioDecOutputThread()
  {
      while (true) {
          if(!isStarted_){
             return;
          }
          std::unique_lock<std::mutex> lock(audioDecContext_->outputMutex_);
          // Block the output thread until the program execution ends, or the output queue is not empty.
          bool condRet = audioDecContext_->outputCond_.wait_for(
              lock, 5s, [this]() { return !isStarted_  | !audioDecContext_->outputBufferInfoQueue_.empty(); });
          if(!isStarted_ || audioDecContext_->outputBufferInfoQueue_.empty()){
             return;
          }
          // Obtain the output buffer.
          CodecBufferInfo bufferInfo = audioDecContext_->outputBufferInfoQueue_.front();
          audioDecContext_->outputBufferInfoQueue_.pop();
          if(bufferInfo.attr.flags & AVCODEC_BUFFER_FLAGS_EOS){
             return;
          }
          audioDecContext_->outputFrameCount_++;
          // Obtain the decoded PCM data.
          uint8_t *source = OH_AVBuffer_GetAddr(reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer));
          OH_AVFormat * format = OH_AVBuffer_GetParameter(reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer));
          uint8_t * metadata;
          size_t size;
          // Obtain metadata.
          OH_AVFormat_GetBuffer(format, OH_MD_KEY_AUDIO_VIVID_METADATA, &metadata, &size);
  #ifdef DEBUG_DECODE
          if (audioOutputFile_.is_open()) {
              audioOutputFile_.write((const char*)OH_AVBuffer_GetAddr(reinterpret_cast<OH_AVBuffer *>(bufferInfo.buffer)), bufferInfo.attr.size);
          }
  #endif
          lock.unlock();
          int32_t ret = audioDecoder_->FreeOutputData(bufferInfo.bufferIndex);
          if(ret != 0){
              return;
          }
      }
  }
  ```
6. Start the decoder.
  ```
  int ret = OH_AudioCodec_Start(decoder);
  ```
7. Stop the decoder, and release the decoder instance.
  ```
  OH_AudioCodec_Stop(decoder);
  OH_AudioCodec_Destroy(decoder);
  decoder = nullptr;
  ```
