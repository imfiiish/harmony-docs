---
title: "Using AVPlayer to Play Videos (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ndk-avplayer-for-video-playback
fileName: using-ndk-avplayer-for-video-playback
lang: en
section: "Guides and API references > Guides > Media > Media Kit > Media Development (C/C++) > Playback"
updated: "2026-12-02 11:48:02"
---
# Using AVPlayer to Play Videos (C/C++)

The [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer) is used to play raw media assets in an end-to-end manner. In this topic, you will learn how to use the AVPlayer to play a complete video.

The full playback process includes creating an AVPlayer instance, setting callback functions, setting the media asset to play, setting playback parameters (volume, speed, and focus mode), setting the playback window, controlling playback (play, pause, seek, and stop), resetting the playback configuration, and releasing the AVPlayer instance.

During application development, you can obtain the playback process information through the callbacks [OH_AVPlayerOnInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfocallback) and [OH_AVPlayerOnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerrorcallback) of the AVPlayer. If the application performs an operation when the AVPlayer is not in the given state, the system may throw an exception or generate other undefined behavior.

**Playback state changes:**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/qRpBaTfKQyWKm2nw1RlK1Q/en-us_image_0000002828549993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8A8C733CE1A32A2028DD6F99CB82A6B4115C508C40D0910974694D89AE5C40A)

For details about the states, see [AVPlayerState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate). When playback is in the AV_PREPARED, AV_PLAYING, AV_PAUSED, or AV_COMPLETED state, the playback engine is in working state, which consumes considerable system memory. When you do not need the player temporarily, call reset() or release() to reclaim memory resources and properly manage resource utilization.

#### Development Tips

This topic describes only how to implement the playback of a media asset. In practice, background playback and playback conflicts may be involved. You can refer to the following description to handle the situation based on your service requirements.

- If you want the application to continue playing the media asset in the background or when the screen is off, use the [AVSession](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-access-scene) and [continuous task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task) to prevent the playback from being forcibly interrupted by the system. Only ArkTS APIs are provided.
- If the media asset being played involves audio, the playback may be interrupted by other applications based on the system audio management policy. (For details, see [Processing Audio Interruption Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-playback-concurrency).) It is recommended that the player application proactively listen for audio interruption events [AV_INFO_TYPE_INTERRUPT_EVENT](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayeroninfotype) through [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and handle the events accordingly to avoid the inconsistency between the application status and the expected effect.
- When a device is connected to multiple audio output devices, the application can listen for audio output device changes [AV_INFO_TYPE_AUDIO_OUTPUT_DEVICE_CHANGE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayeroninfotype) through [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and perform the processing accordingly.
- During the playback, an internal error may occur, for example, network data download failure or media service unavailability. You are advised to set an error callback through [OH_AVPlayer_SetOnErrorCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setonerrorcallback) and handle the error based on the error type.
- Use [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and [OH_AVPlayer_SetOnErrorCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setonerrorcallback) to set the information callback [OH_AVPlayerOnInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfocallback) and error callback [OH_AVPlayerOnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerrorcallback), respectively. After [OH_AVPlayerOnInfoCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfocallback) is set, the callback [OH_AVPlayerOnInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeroninfo) set through [OH_AVPlayer_SetPlayerCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setplayercallback) is not executed. After [OH_AVPlayerOnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerrorcallback) is set, the callback [OH_AVPlayerOnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#oh_avplayeronerror) set through [OH_AVPlayer_SetPlayerCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setplayercallback) is not executed.

#### How to Develop

Link the following dynamic libraries in the CMake script:

```
target_link_libraries(entry PUBLIC
    libavplayer.so
    libnative_media_core.so
    libhilog_ndk.z.so
)
```

To use [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and [OH_AVPlayer_SetOnErrorCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setonerrorcallback) to set the information callback and error callback, link libnative_media_core.so in the CMake script.

To use system logging, include the following header file:

```
#include <hilog/log.h>
```

Link libhilog_ndk.z.so in the CMake script.

You can use C/C++ APIs related to video playback by including the header files [avplayer.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h), [avplayer_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h), and [native_averrors.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h).

Read [AVPlayer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer) for the API reference.

1. Create an AVPlayer instance by calling [OH_AVPlayer_Create()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_create). The AVPlayer is initialized to the [AV_IDLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate) state.
2. Set callback listener functions: Call [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and [OH_AVPlayer_SetOnErrorCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setonerrorcallback) to set the information listener callback function and error listener callback function for use in full-process scenarios. The supported listener callback functions include:
  | Callback Type | Description |
  | --- | --- |
  | OH_AVPlayerOnInfoCallback | Mandatory callback function; used to listen for player process information. The listener must be set when the player is in the AV_IDLE state and before any resource setting API is called. If the listener is set after calling a resource setting API, information events reported during resource setting may be missed. |
  | OH_AVPlayerOnErrorCallback | Mandatory callback function; used to listen for player error information. The listener must be set when the player is in the AV_IDLE state and before any resource setting API is called. If the listener is set after calling a resource setting API, error events reported during resource setting may be missed. |
  The application can obtain more information from the callbacks set by calling [OH_AVPlayer_SetOnInfoCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setoninfocallback) and [OH_AVPlayer_SetOnErrorCallback()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setonerrorcallback). In addition, it can set **userData** to distinguish different AVPlayer instances.
3. Set the media asset. Specifically, call [OH_AVPlayer_SetURLSource()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_seturlsource) to set the URL of the media asset. The AVPlayer enters the [AV_INITIALIZED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate) state.
4. (Optional) Set the audio stream type by calling [OH_AVPlayer_SetAudioRendererInfo()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setaudiorendererinfo).
5. (Optional) Set the audio interruption mode by calling [OH_AVPlayer_SetAudioInterruptMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setaudiointerruptmode).
6. Set the playback window: Call [OH_AVPlayer_SetVideoSurface()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setvideosurface) to set the playback window. This function must be called after OH_AVPlayer_SetURLSource() and before OH_AVPlayer_Prepare().
7. Prepare for the playback by calling [OH_AVPlayer_Prepare()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_prepare). The AVPlayer enters the [AV_PREPARED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate) state. In this case, you can obtain the duration and set the volume.
8. (Optional) Set the audio effect mode of the AVPlayer by calling [OH_AVPlayer_SetAudioEffectMode()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_setaudioeffectmode).
9. Control the playback. You can call [OH_AVPlayer_Play()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_play), [OH_AVPlayer_Pause()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_pause), [OH_AVPlayer_Seek()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_seek), and [OH_AVPlayer_Stop()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_stop) to trigger different control operations.
10. (Optional) Reset the media asset by calling [OH_AVPlayer_Reset()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_reset). The AVPlayer enters the [AV_IDLE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate) state again and you can change the media asset URL.
11. Exit the playback. Specifically, call [OH_AVPlayer_Release()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-h#oh_avplayer_release) to destroy the instance. The AVPlayer enters the [AV_RELEASED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avplayer-base-h#avplayerstate) state and exits the playback. Further actions on the AVPlayer instance may lead to undefined behavior, such as the process crashing or the application terminating unexpectedly.

#### Running the Sample Project

1. Create a project, download the [sample project](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/DocsSample/Media/AVPlayer/AVPlayerNDKVideo), and copy its resources to the corresponding directories.
  ```
  AVPlayerNDKVideo
  entry/src/main/ets/
  └── pages
      └── Index.ets (playback page)
  entry/src/main/
  ├── cpp
  │   ├── types
  │   │   └── libentry
  │   │       └── Index.d.ts (JavaScript mapping of NDK functions)
  │ ├── CMakeLists.txt (CMake script)
  │   └── napi_init.cpp (NDK functions)
  └── resources
      ├── base
      │   ├── element
      │   │   ├── color.json
      │   │   ├── float.json
      │   │   └── string.json
      │   └── media
      │       ├── ic_video_play.svg (play button image resource)
      │       └── ic_video_pause.svg (pause button image resource)
      └── rawfile
          └── test1.mp4 (video resource)
  ```
2. Compile and run the project.
