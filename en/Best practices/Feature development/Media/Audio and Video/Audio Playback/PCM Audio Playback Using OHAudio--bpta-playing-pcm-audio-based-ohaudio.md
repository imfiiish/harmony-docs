---
title: "PCM Audio Playback Using OHAudio"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-ohaudio
fileName: bpta-playing-pcm-audio-based-ohaudio
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Playback"
updated: "2026-11-23 13:49:15"
---
# PCM Audio Playback Using OHAudio

#### Overview

**OHAudio** provides native APIs for audio playback and supports only PCM format. This guide demonstrates how to implement PCM playback using **OHAudio**, covering scenarios such as basic playback controls, precise seeking, muted playback, speed adjustment, volume control, focus management, background playback with media controller integration, and cold start.

The implementation results are shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fd/v3/nKnCSyTGQ66oRR4MWdACuA/en-us_image_0000002823964067.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5C329183B4E7375287B58262EDCF26ED37197D327ECF64F6689E6F5FAFE2FDB)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/ica72S_pRZOBHZduMptflw/en-us_image_0000002823964065.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=3528FC4FDD180C623F617733206F8FF6CD074517CA5C996D019C1B9D123DB01F)![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/1Jrcd_atQce8y7zDVQdu2Q/en-us_image_0000002824004049.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5CA71E1DC69C430E289BB12F395C6C180C5599BE12023268A0E2823A2D28330)

#### Scenario Analysis

| Scenario | Description | Implementation |
| --- | --- | --- |
| [Basic Playback Controls](#section1764813377511) | Load, play, pause, and release audio resources, along with other basic playback controls. | Use the [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio) module. |
| [Seek Playback](#section16920851193717) | Slide the progress bar to jump to a specific playback position. | Use the [Slider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-slider) component to implement the progress bar. In the callback set by [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback), fetch audio data starting from the target position and write it to the callback to implement seek playback. |
| [Muted Playback](#section125715278533) | Enable or disable muted playback via a toggle on the screen button. | Use the [OH_AudioRenderer_SetSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setsilentmodeandmixwithothers) method to toggle the muted state. |
| [Track Switching](#section590418431566) | Switch between tracks by tapping the previous or next button, or selecting a different track from the playlist. | Call the [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback) API to set the callback for writing audio data. In the callback function: Different audio resources are written into the data buffer to implement track switching. |
| [Speed Adjustment](#section189460361122) | Adjust the playback speed using a speed control panel. | Use [OH_AudioRenderer_SetSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setspeed) to set the playback speed. |
| [Volume Control](#section88718617116) | Adjust the playback volume using a volume control panel. | Call [OH_AudioRenderer_SetVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setvolume) to set the playback volume. |
| [Integration with the Media Controller](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section06660114245) | Manage playback, pausing, track switching, progress adjustment, and loop mode toggling via the media controller. | For details on the principle, solution, and development procedure, see [Integration with the Media Controller](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section06660114245). |
| [Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section1749719114143) | Sustain audio playback when the app moves to the background. | For details on the principle, solution, and development procedure, see [Background Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section1749719114143). |
| [Cold Start and Historical Playlist](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section476545143517) | Resume playback via the media controller's play button or historical playlist after the app process is terminated. | For details on the principle, solution, and development procedure, see [Cold Start and Historical Playlist](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section476545143517). |
| [Low-Power Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-saving-for-playback) | Low-power audio playback is an audio rendering solution implemented through hardware-software-chip synergy. It expands the internal buffer of the audio renderer, enabling the system to fill high-capacity audio data in a single operation. This allows the primary processor to extend sleep cycles, reducing the overhead of frequent data handling and the system-level power consumption. | For details, see [Low-Power Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-saving-for-playback). |

#### Basic Playback Controls

#### When to Use

Use [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio) to implement core audio playback capabilities, including audio resource loading, playing, pausing, stopping, and releasing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/dYmH5tKIQg-1iHJJ1SAnmA/en-us_image_0000002823964059.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A534B3B7BC72B4B18571506B1BC84F118C5C45D81FBA0810C27F79C604582B6)

#### How to Implement

Create an audio stream builder instance using the [OH_AudioStreamBuilder_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_create) API. To implement resource loading, you need to register a callback by calling [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback) to write audio data into the callback. You can use [OH_AudioRenderer_Start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_start), [OH_AudioRenderer_Pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_pause), [OH_AudioRenderer_Stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_stop), and [OH_AudioRenderer_Release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_release) to manage the audio playback state, covering audio playing, pausing, stopping, and releasing. For details about the relationship between the calling of different OHAudio APIs and the status changes, see [(Recommended) Using OHAudio for Audio Playback (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-playback).

#### How to Develop

1. Create an audio stream builder instance.

```
void OHAudioPlayer::InitPlayer() {
    // Check the residual status of the previous player
    if ((audioRenderer != nullptr) || (rendererBuilder != nullptr) || (audioFileOprInfo != nullptr)) {
        OH_LOG_INFO(LOG_APP, "Previous audio player or builder or fileInfo remained and release it.");
        ReleasePlayer();
    }

    // Create stream builder
    OH_AudioStream_Type streamType = AUDIOSTREAM_TYPE_RENDERER;
    auto ret = OH_AudioStreamBuilder_Create(&rendererBuilder, streamType);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Create stream builder failed, ret: %{public}d", ret);
        return;
    }

//    ret = OH_AudioStreamBuilder_SetLatencyMode(rendererBuilder, AUDIOSTREAM_LATENCY_MODE_FAST);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Set latencyMode failed, ret: %{public}d", ret);
        return;
    }
    OH_LOG_INFO(LOG_APP, "Set latencyMode success, ret: %{public}d", ret);

    // New audioFileOprInfo instance
    audioFileOprInfo = new AudioFileOprInfo();

    // Configure audio parameters
    // Set audio sample rate
    (void)OH_AudioStreamBuilder_SetSamplingRate(rendererBuilder, 48000);
    // Set audio channel count
    (void)OH_AudioStreamBuilder_SetChannelCount(rendererBuilder, 2);
    // Set audio sample format
    (void)OH_AudioStreamBuilder_SetSampleFormat(rendererBuilder, AUDIOSTREAM_SAMPLE_S16LE);
    // Set audio encode type
    (void)OH_AudioStreamBuilder_SetEncodingType(rendererBuilder, AUDIOSTREAM_ENCODING_TYPE_RAW);
    // Set audio render info
    (void)OH_AudioStreamBuilder_SetRendererInfo(rendererBuilder, AUDIOSTREAM_USAGE_MUSIC);
    SecondBufferWalk = (48000 * 2 * 16) / 8;
    // Configure audio callback
    // Set audio interrupt callback
    (void)OH_AudioStreamBuilder_SetRendererInterruptCallback(rendererBuilder, OnAudioInterruptEvent, nullptr);
    // Set audio render error callback
    (void)OH_AudioStreamBuilder_SetRendererErrorCallback(rendererBuilder, OnAudioErrorEvent, nullptr);
    // Set audio render write data callback
    (void)OH_AudioStreamBuilder_SetRendererWriteDataCallback(rendererBuilder, OnAudioRendererWriteDataEvent,
                                                             reinterpret_cast<void *>(audioFileOprInfo));

    ret = OH_AudioStreamBuilder_GenerateRenderer(rendererBuilder, &audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Create audio renderer failed, ret: %{public}d", ret);
        ReleasePlayer();
    }
    OH_LOG_INFO(LOG_APP, "Init player successfully.");
}
```

2. Load audio resources.

```
void OHAudioPlayer::LoadSongInfo(uint32_t songFd, uint32_t songFileSize, uint32_t songDuration,
                                 uint32_t songFileOffset) {
    if (audioFileOprInfo == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioFileOprInfo is null.");
        return;
    }

    audioFileOprInfo->songFd = songFd;
    audioFileOprInfo->songFileSize = songFileSize;
    audioFileOprInfo->songDuration = songDuration;
    audioFileOprInfo->songFileOffset = songFileOffset;
    audioFileOprInfo->songCurrentOffset = 0;
    (void)lseek(audioFileOprInfo->songFd, songFileOffset, SEEK_SET);

    OH_LOG_INFO(LOG_APP,
                "Load song information successfully. "
                "Song fd: %{public}d, "
                "file size: %{public}d, "
                "Song duration: %{public}d."
                "file offset: %{public}d.",
                songFd, songFileSize, songDuration, songFileOffset);
}
```

3. Call [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback) to set the audio data write callback. Fetch the audio data and write it into the callback function to implement data loading.

```
// Custom data write function
static OH_AudioData_Callback_Result OnAudioRendererWriteDataEvent([[maybe_unused]] OH_AudioRenderer *audioRenderer,
                                                                  void *userData, void *audioData,
                                                                  int32_t audioDataSize) {
    auto audioFileOprInfo = reinterpret_cast<AudioFileOprInfo *>(userData);
    auto readSize = read(audioFileOprInfo->songFd, audioData, audioDataSize);
    audioFileOprInfo->songCurrentOffset += audioDataSize;
    if (audioFileOprInfo->songCurrentOffset >= audioFileOprInfo->songFileSize) {
        audioFileOprInfo->songCurrentOffset = audioFileOprInfo->songFileSize;
    }
    if ((readSize < 0) || (readSize > audioDataSize)) {
        OH_LOG_ERROR(LOG_APP, "Read audio data error.");
        return AUDIO_DATA_CALLBACK_RESULT_INVALID;
    }
    if (readSize == 0) {
        OH_LOG_INFO(LOG_APP, "Read audio file end.");
        audioFileOprInfo->isReadEnd = true;
        if (audioFileOprInfo->isNeedLoop) {
            OH_LOG_INFO(LOG_APP, "Need to loop play and reset fd to file head.");
            (void)lseek(audioFileOprInfo->songFd, 0, SEEK_SET);
            audioFileOprInfo->isReadEnd = false;
        }
    }

    return AUDIO_DATA_CALLBACK_RESULT_VALID;
}
```

4. Start audio playback.

```
void OHAudioPlayer::PlaySong() {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_Start(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Play song failed, ret: %{public}d", ret);
        return;
    }

    OH_LOG_INFO(LOG_APP, "Play song successfully.");
}
```

5. Pause playback.

```
void OHAudioPlayer::PauseSong() {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_Pause(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Pause song failed, ret: %{public}d", ret);
        return;
    }

    OH_LOG_INFO(LOG_APP, "Pause song successfully.");
}
```

6. Stop playback.

```
void OHAudioPlayer::StopSong() {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_Stop(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Stop song failed, ret: %{public}d", ret);
        return;
    }
    ret = OH_AudioRenderer_Flush(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Flush song failed, ret: %{public}d", ret);
        return;
    }
    OH_LOG_INFO(LOG_APP, "Stop song successfully.");
}
```

7. Release the instance to terminate playback.

```
void OHAudioPlayer::ReleasePlayer() {
    if (rendererBuilder != nullptr) {
        OH_AudioStreamBuilder_Destroy(rendererBuilder);
        rendererBuilder = nullptr;
    }

    if (audioRenderer != nullptr) {
        OH_AudioRenderer_Release(audioRenderer);
        audioRenderer = nullptr;
    }

    if (audioFileOprInfo != nullptr) {
        delete audioFileOprInfo;
        audioFileOprInfo = nullptr;
    }

    OH_LOG_INFO(LOG_APP, "Release player successfully.");
}
```

#### Seek Playback

#### When to Use

Tap or drag the progress bar to seek to a specific timestamp.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/KBk5j4PpRl2px_AtzmI7kg/en-us_image_0000002795564018.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=46CBBC6E63C68AD309DAC91D6E98B511381722AFB5B0D4CC6039B1721F52D8CE)

#### How to Implement

The [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section5752111843915) section of [Seek Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section16920851193717) in [PCM Audio Playback Using AudioRender](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer) explains how to determine a resource's start position based on the number of bytes processed per second. This section introduces an alternative method: calculating the target audio frame's start position by using the ratio of the target time to the total track duration. Audio is fundamentally a continuous stream of samples. Whether during capture, encoding, playback, or network transmission, data cannot be processed byte-by-byte; it must be handled in audio frames.

When using ratio-based calculations, simply finding the target byte position is not enough. You must calculate the start position of the target audio frame corresponding to that byte count and use the position as the actual playback entry point. You cannot use the number of bytes as the start position; doing so may result in an incomplete audio frame, which causes audio noise.

Target byte position = (Target time/Total duration of the track) x Total file length

Start position of the target audio frame = Target byte position - (Target byte position % Bytes per second of PCM)

For the method of calculating bytes per second of PCM, refer to the [How to Implement](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section5752111843915) section of [Seek Playback](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer#section16920851193717) in [PCM Audio Playback Using AudioRender](https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-playing-pcm-audio-based-audiorenderer).

#### How to Develop

1. Calculate the bytes per second for the PCM data based on the configuration.

```
// Configure audio parameters
// Set audio sample rate
(void)OH_AudioStreamBuilder_SetSamplingRate(rendererBuilder, 48000);
// Set audio channel count
(void)OH_AudioStreamBuilder_SetChannelCount(rendererBuilder, 2);
// Set audio sample format
(void)OH_AudioStreamBuilder_SetSampleFormat(rendererBuilder, AUDIOSTREAM_SAMPLE_S16LE);
// ...
SecondBufferWalk = (48000 * 2 * 16) / 8;
```

2. Calculate the start position of the target audio frame corresponding to the target timestamp.

```
// Get audio file offset value by seek timeStamp
static uint32_t GetAudioFileOffset(uint32_t songDuration, float targetTimeStamp, uint32_t fileSize) {
    uint32_t fileOffset = floor((targetTimeStamp / songDuration) * fileSize);
    uint32_t frameOffset = fileOffset - fileOffset % OHAudioPlayer::GetInstance().SecondBufferWalk;
    OH_LOG_INFO(LOG_APP,
                "file offset: %{public}d,"
                "frame offset: %{public}d",
                fileOffset, frameOffset);
    return frameOffset;
}
```

3. Execute the seek method to calculate the corresponding start position.

```
void OHAudioPlayer::SeekPlaySong(uint32_t timeStamp) {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }
    OH_LOG_INFO(LOG_APP, "ms is %{public}d in SeekPlaySong", timeStamp);
    auto fileOffset = GetAudioFileOffset(audioFileOprInfo->songDuration, timeStamp, audioFileOprInfo->songFileSize);
    audioFileOprInfo->songCurrentOffset = fileOffset;
    // Add whole file offset value
    fileOffset += audioFileOprInfo->songFileOffset;
    OH_LOG_INFO(LOG_APP, "current offset is  %{public}d , songCurrentOffset is %{public}d ,fileOffset is %{public}d ",
                audioFileOprInfo->songCurrentOffset, audioFileOprInfo->songFileOffset, fileOffset);

    auto pos = lseek(audioFileOprInfo->songFd, fileOffset, SEEK_SET);
    if (pos == -1) {
        OH_LOG_ERROR(LOG_APP, "Seek position failed.");
        return;
    }

    if (pos == audioFileOprInfo->songFileSize) {
        audioFileOprInfo->isReadEnd = true;
        OH_LOG_INFO(LOG_APP, "Seek audio file end.");
        return;
    }

    OH_LOG_INFO(LOG_APP, "Seek position successfully.");
}
```

4. In the callback set by [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback), fetch audio data starting from the start position and write it to the callback to implement seek playback.

```
// Custom data write function
static OH_AudioData_Callback_Result OnAudioRendererWriteDataEvent([[maybe_unused]] OH_AudioRenderer *audioRenderer,
                                                                  void *userData, void *audioData,
                                                                  int32_t audioDataSize) {
    auto audioFileOprInfo = reinterpret_cast<AudioFileOprInfo *>(userData);
    auto readSize = read(audioFileOprInfo->songFd, audioData, audioDataSize);
    audioFileOprInfo->songCurrentOffset += audioDataSize;
    if (audioFileOprInfo->songCurrentOffset >= audioFileOprInfo->songFileSize) {
        audioFileOprInfo->songCurrentOffset = audioFileOprInfo->songFileSize;
    }
    if ((readSize < 0) || (readSize > audioDataSize)) {
        OH_LOG_ERROR(LOG_APP, "Read audio data error.");
        return AUDIO_DATA_CALLBACK_RESULT_INVALID;
    }
    if (readSize == 0) {
        OH_LOG_INFO(LOG_APP, "Read audio file end.");
        audioFileOprInfo->isReadEnd = true;
        if (audioFileOprInfo->isNeedLoop) {
            OH_LOG_INFO(LOG_APP, "Need to loop play and reset fd to file head.");
            (void)lseek(audioFileOprInfo->songFd, 0, SEEK_SET);
            audioFileOprInfo->isReadEnd = false;
        }
    }

    return AUDIO_DATA_CALLBACK_RESULT_VALID;
}
```

#### Muted Playback

#### When to Use

Enable or disable muted playback via a toggle on the screen button.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a7/v3/mRpQkSZQTL6A9KyVJnI35w/en-us_image_0000002795404066.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=61EB809FBC1E35DE5B8F16BAFF41737AB58D468EA6745FC119D136FF384A3183)

#### How to Implement

Use the [OH_AudioRenderer_SetSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setsilentmodeandmixwithothers) method to toggle the muted state.

#### How to Develop

Call [OH_AudioRenderer_SetSilentModeAndMixWithOthers()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setsilentmodeandmixwithothers) and pass **true** to the second input parameter to set the muted playback mode.

```
void OHAudioPlayer::SetSilentMode(bool isSilentMode) {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_SetSilentModeAndMixWithOthers(audioRenderer, isSilentMode);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Set silent mode failed, ret: %{public}d", ret);
        return;
    }

    OH_LOG_INFO(LOG_APP, "Set silent mode successfully.");
}
```

#### Track Switching

#### When to Use

Switch between tracks by tapping the previous or next button, or selecting a different track from the playlist.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/45/v3/_YEjv1UJQB6SlSGlQ17VTQ/en-us_image_0000002824004047.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=754544EC54AAE158CF391BAD2BE9471DDB462DE9FE86D0E4FB60B9C7FA539484)

#### How to Implement

Track switching is achieved through the loading of different resource files and the reading of resource data within the callback set by [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback).

#### How to Develop

1. Stop the current track and flush the buffer to prevent noise.

```
void OHAudioPlayer::StopSong() {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_Stop(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Stop song failed, ret: %{public}d", ret);
        return;
    }
    ret = OH_AudioRenderer_Flush(audioRenderer);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Flush song failed, ret: %{public}d", ret);
        return;
    }
    OH_LOG_INFO(LOG_APP, "Stop song successfully.");
}
```

2. Fetch the next track resource based on the switching mode and execute playback.

```
async playNext() {
  await this.stop();
  let nextIndex = this.musicIndex;
  switch (this.playMode) {
    case MusicPlayMode.SINGLE_CYCLE:
      break;
    case MusicPlayMode.ORDER:
      if (this.musicIndex === this.songList.length - 1) {
        nextIndex = 0;
      } else {
        nextIndex += 1;
      }
      break;
    case MusicPlayMode.RANDOM:
      nextIndex = this.setRandom();
      break;
    default:
      break;
  }
  this.updateMusicIndex(nextIndex);
  await this.loadSongAsset();
  Logger.info(TAG, `nextIndex is ${nextIndex}`);
  await this.play();
}
```

3. Call the [OH_AudioStreamBuilder_SetRendererWriteDataCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_setrendererwritedatacallback) API to set the callback for writing audio data. Different audio resources are written into the data buffer within the callback to implement track switching.

```
// Custom data write function
static OH_AudioData_Callback_Result OnAudioRendererWriteDataEvent([[maybe_unused]] OH_AudioRenderer *audioRenderer,
                                                                  void *userData, void *audioData,
                                                                  int32_t audioDataSize) {
    auto audioFileOprInfo = reinterpret_cast<AudioFileOprInfo *>(userData);
    auto readSize = read(audioFileOprInfo->songFd, audioData, audioDataSize);
    audioFileOprInfo->songCurrentOffset += audioDataSize;
    if (audioFileOprInfo->songCurrentOffset >= audioFileOprInfo->songFileSize) {
        audioFileOprInfo->songCurrentOffset = audioFileOprInfo->songFileSize;
    }
    if ((readSize < 0) || (readSize > audioDataSize)) {
        OH_LOG_ERROR(LOG_APP, "Read audio data error.");
        return AUDIO_DATA_CALLBACK_RESULT_INVALID;
    }
    if (readSize == 0) {
        OH_LOG_INFO(LOG_APP, "Read audio file end.");
        audioFileOprInfo->isReadEnd = true;
        if (audioFileOprInfo->isNeedLoop) {
            OH_LOG_INFO(LOG_APP, "Need to loop play and reset fd to file head.");
            (void)lseek(audioFileOprInfo->songFd, 0, SEEK_SET);
            audioFileOprInfo->isReadEnd = false;
        }
    }

    return AUDIO_DATA_CALLBACK_RESULT_VALID;
}
```

#### Speed Adjustment

#### When to Use

Adjust the playback speed using a speed control panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/oek0oGQ4RIap2ShpVrzfhA/en-us_image_0000002795404074.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=03ABDA0D1F4B39DB072691E6F5A1E93F43FA31A9017356067C7C7A7B518F9F00)

#### How to Implement

Obtain the target speed value from the speed control panel and pass the value to the [OH_AudioRenderer_SetSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setspeed) API.

#### How to Develop

1. Obtain the speed value from the speed control panel and pass it to the [OH_AudioRenderer_SetSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setspeed) API.

```
Slider({
  value: this.speed,
  min: 0.25,
  max: 4,
  step: 0.25,
  style: SliderStyle.OutSet
})
  .layoutWeight(1)
  .showTips(true, this.speed.toString())
  .showSteps(true)
  .onChange((value: number, mode: SliderChangeMode) => {
    this.speed = value;
    MediaControlCenter.getInstance().setSpeed(this.speed);
    Logger.info(TAG, 'value:' + value + 'mode:' + mode.toString());
  })
```

2. Set the playback speed using the [OH_AudioRenderer_SetSpeed()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setspeed) API within the supported range.

```
void OHAudioPlayer::SetPlayingSpeed(float speed) {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }
    auto ret = OH_AudioRenderer_SetSpeed(audioRenderer, speed);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Set playing speed failed, ret: %{public}d", ret);
        return;
    }

    OH_LOG_INFO(LOG_APP, "Set playing speed successfully.");
}
```

#### Volume Control

#### When to Use

Adjust the playback volume using a volume control panel.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/x52G2qonQg-jJFy2VHqFIQ/en-us_image_0000002795564010.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=66BD31ED952330DF6F2D31C26F9D9B4CD7395BE32B85E2A90F98658F198DBAB9)

#### How to Implement

Obtain the target volume value from the volume control panel and pass the value to the [OH_AudioRenderer_SetVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setvolume) API.

#### How to Develop

1. Obtain the volume value from the volume control panel and pass it to the [setVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#setvolume9) API.

```
Slider({
  value: this.volume,
  min: 0,
  max: 1,
  step: 0.1,
  style: SliderStyle.OutSet
})
  .showTips(false)
  .layoutWeight(1)
  .onChange((value: number, mode: SliderChangeMode) => {
    this.volume = value;
    // ...
  })
```

2. Call [OH_AudioRenderer_SetVolume()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiorenderer-h#oh_audiorenderer_setvolume) and pass the volume value to the second parameter to set the volume of the current audio stream.

```
void OHAudioPlayer::SetPlayingVolume(float volume) {
    if (audioRenderer == nullptr) {
        OH_LOG_ERROR(LOG_APP, "The audioRenderer is null.");
        return;
    }

    auto ret = OH_AudioRenderer_SetVolume(audioRenderer, volume);
    if (ret != AUDIOSTREAM_SUCCESS) {
        OH_LOG_ERROR(LOG_APP, "Set stream volume failed, ret: %{public}d", ret);
        return;
    }

    OH_LOG_INFO(LOG_APP, "Set stream volume successfully.");
}
```

#### Sample Code

- PCM Audio Playback Using OHAudio
