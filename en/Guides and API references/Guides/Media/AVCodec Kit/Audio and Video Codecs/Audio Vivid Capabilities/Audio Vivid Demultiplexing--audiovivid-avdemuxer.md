---
title: "Audio Vivid Demultiplexing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audiovivid-avdemuxer
fileName: audiovivid-avdemuxer
lang: en
section: "Guides and API references > Guides > Media > AVCodec Kit > Audio and Video Codecs > Audio Vivid Capabilities"
updated: "2026-12-02 11:47:58"
---
# Audio Vivid Demultiplexing

After obtaining an MP4 file encapsulated by Audio Vivid, call the demuxer APIs to select an audio track, read each frame of data, and [send the frames to the decoder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audiovivid-audiodecoder). For details about the APIs, see [AVDemuxer API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/avcodec-module).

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
#include <string.h>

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

#### How to Develop

1. Create a demuxer instance.
  ```
  // Obtain the FD and size from the TS code.
  let inputFile = fs.openSync(filepath,fs.OpenMode.READ_ONLY);
  if (inputFile) {
      let inputFileState = fs.statSync(inputFile.fd);
      let inputFileSize = inputFileState.size;
  }
  ```
  ```
  //C++ code
  OH_AVSource *source = OH_AVSource_CreateWithFD(inputFd,0,inputFileSize);
  OH_AVDemuxer *demuxer = OH_AVDemuxer_CreateWithSource(source);
  auto sourceFormat = std::shared_ptr<OH_AVFormat>(OH_AVSource_GetSourceFormat(source_), OH_AVFormat_Destroy);
  int32_t trackCount = 0;
  OH_AVFormat_GetIntValue(sourceFormat.get(), OH_MD_KEY_TRACK_COUNT, &trackCount);
  ```
2. Select an audio track.
  ```
  int32_t trackCount = 0;
  OH_AVFormat_GetIntValue(sourceFormat.get(), OH_MD_KEY_TRACK_COUNT, &trackCount);
  for (int32_t index = 0; index < trackCount; index++) {
  int trackType = -1;
  auto trackFormat =
      std::shared_ptr<OH_AVFormat>(OH_AVSource_GetTrackFormat(source_, index), OH_AVFormat_Destroy);
  // Obtain the track type.
  OH_AVFormat_GetIntValue(trackFormat.get(), OH_MD_KEY_TRACK_TYPE, &trackType);
  // Determine whether the current track is an audio track.
  if (trackType == MEDIA_TYPE_AUD) {
      // Select an audio track.
      OH_AVDemuxer_SelectTrackByID(demuxer, index);
      // Obtain the bit depth.
      OH_AVFormat_GetIntValue(trackFormat.get(), OH_MD_KEY_AUDIO_SAMPLE_FORMAT, &info.audioSampleFormat);
      // Obtain the number of audio channels.
      OH_AVFormat_GetIntValue(trackFormat.get(), OH_MD_KEY_AUD_CHANNEL_COUNT, &info.audioChannelCount);
      // Obtain the audio channel layout.
      OH_AVFormat_GetLongValue(trackFormat.get(), OH_MD_KEY_CHANNEL_LAYOUT, &info.audioChannelLayout);
      // Obtain the sampling rate.
      OH_AVFormat_GetIntValue(trackFormat.get(), OH_MD_KEY_AUD_SAMPLE_RATE, &info.audioSampleRate);
      // Obtain additional configuration information.
      uint8_t *addr = nullptr;
      OH_AVFormat_GetBuffer(trackFormat.get(), OH_MD_KEY_CODEC_CONFIG, &addr, &info.audioCodecSize);
      memcpy((void *)info.audioCodecConfig, (void *)addr, info.audioCodecSize);
      // Obtain the decoder type.
      char *audioCodecMime;
      OH_AVFormat_GetStringValue(trackFormat.get(), OH_MD_KEY_CODEC_MIME, const_cast<char const **>(&audioCodecMime));
      info.audioCodecMime = audioCodecMime;
      int32_t trackId = index;
      break;
      }
  }
  ```
3. Read each frame of data.
  ```
  OH_AVBuffer *buffer;
  int32_t ret = OH_AVDemuxer_ReadSampleBuffer(demuxer, trackId, buffer);
  ```
4. Release the demuxer instance.
  ```
  int32_t Release()
  {
      if (demuxer != nullptr) {
          OH_AVDemuxer_Destroy(demuxer);
          demuxer = nullptr;
      }
      if (source != nullptr) {
          OH_AVSource_Destroy(source);
          source = nullptr;
      }
      return AVCODEC_SAMPLE_ERR_OK;
  }
  ```
