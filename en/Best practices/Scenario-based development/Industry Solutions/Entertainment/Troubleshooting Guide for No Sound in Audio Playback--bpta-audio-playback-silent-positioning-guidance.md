---
title: "Troubleshooting Guide for No Sound in Audio Playback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-scenario/bpta-audio-playback-silent-positioning-guidance
fileName: bpta-audio-playback-silent-positioning-guidance
lang: en
section: "Best practices > Scenario-based development > Industry Solutions > Entertainment"
updated: "2026-11-23 13:52:41"
---
# Troubleshooting Guide for No Sound in Audio Playback

#### Overview

No sound in audio playback mainly occurs in the following scenarios: no sound at playback start, no sound due to abnormal interruption, no sound due to abnormal volume, no sound due to foreground/background switching, and no sound due to continuous task exceptions. This document helps you locate such issues in audio playback by using [HiLog Collection](#section1220784418913), [HiLog Analysis](#section57673159105), and [Typical Cases](#section6541633161814).

The following figure shows the audio rendering process.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/Ro5TWnTUQsC5RR8O_PkcTg/en-us_image_0000002824004267.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=E63AABFDC2D13CDC94610AD8EDA3B6D90894985B36DA74618F8DD12D949CCBB5)

- App: start point where a user or upper-layer software initiates an audio playback request.
- AudioRenderer: audio rendering API at the application layer, which is responsible for transferring audio data to lower-layer modules.
- Client: audio client module, which is responsible for communicating with the service process.
- Server: audio server module, which receives audio data from the client. The server distributes the audio data to the sound effect and mixing modules for sound effect processing and multi-channel audio mixing.
- AudioRendererSink: audio rendering receiver, which receives the processed audio data and prepares to transfer it to the hardware layer.
- HDI/HDF: Hardware Driver Interface or Hardware Driver Foundation, which writes audio data to physical audio devices (such as speakers and headsets).

#### HiLog Collection

In the **/data/log/hilog/** directory on the device, use [hilogtool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-tool) to parse the binary log file. You can run the following commands or integrate the commands into a [automatic script](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-tool#automatic-scripts) file in .bat format to parse the log file.

```
@set Ymd=%date:~0,4%_%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%
@set Ymd=%Ymd: =0%
@set Dir=LOG_%YMD%
md %Dir%
hdc file recv /data/log/hilog/ .\%Dir%\
hilogtool parse -i .\%Dir% -d .\%Dir%
pause
```

#### HiLog Analysis

When locating audio issues (such as no sound during playback, frame freezing, and focus conflicts), the domain IDs of the system-side native logs are used to quickly filter and locate key events at the audio framework layer. Common domain IDs of audio-related system-side native logs include C02B12, C02B2B, C02B83, and C02B87.

The logs corresponding to these domain IDs provide the following features:

1. Track the audio stream status:
  Search for the **StreamClientState** keyword to obtain the start/stop status, ID, and type (such as output stream or input stream) of the audio stream.
2. Locate focus conflicts and interruptions:
  Search for the **ActivateAudioInterrupt** keyword to analyze whether the focus of the audio stream is preempted and check the values of **forceType** (interruption type) and **hintType** (interruption hint, for example, **INTERRUPT_HINT_DUCK** indicates that the audio is ducked or the volume is lowered).
3. Detect abnormal data flows:
  Search for the **underrun** keyword to detect data reading exceptions in the server module of the audio framework. Generally, this indicates that the app does not send data to the framework in a timely manner.
4. Monitor instance initialization and release:
  - Search for StreamBuilder to check whether the audio stream builder is successfully created.
  - Analyze whether the AudioRenderer instance is abnormally released (Release) based on StreamClientState.
5. Assist analysis in other scenarios:
  - Analyze the volume setting based on the volume keyword.
  - Analyze the impact of foreground and background switching on audio based on the current foreground APP is keyword.
  - Analyze the audio interruption caused by the cancellation of a continuous background task based on the TASK_DETECTION keyword.

Collect and parse logs (for example, using [hilogtool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-tool)) based on the domain ID. Filter the collected logs using keywords. You can efficiently obtain core information related to audio rendering, mixing, and interruption policies from system logs to locate issues such as no sound, frame freezing, and focus conflicts.

#### Possible Root Causes and Key Log Parsing

1. Failed to initialize the AudioRenderer instance.
  Search for the **StreamBuilder** keyword to obtain the log indicating that the builder is successfully created.
  - If the value of type is 1, AUDIOSTREAM_TYPE_RENDERER (output audio stream) is used.
  - If the value of type is 2, AUDIOSTREAM_TYPE_CAPTURER (input audio stream) is used.
  ```
  .audio/OAudioStreamBuilder: [invalidDomain] [OHAudioStreamBuilder] OAudioStreamBuilder created, type is 2
  .audio/OAudioStreamBuilder: [invalidDomain] [Generate]Generate OHAudioCapturer
  .audio/OAudioCapturer: [invalidDomain] [OHAudioCapturer] OHAudioCapturer created!
  schedule_service/BinderInvoker: BinderInvoker 91: created invoker 677416768
  .audio/AudioCapturer: [Create]Capturer::Create sourceType: 0, uid: -1
  .audio/AudioCapturer: [SetParams]StreamClientState: Capturer::SetParams.
  ```
  ```
  .audio/OAudioStreamBuilder: [invalidDomain] [OAudioStreamBuilder] OAudioStreamBuilder created, type is 1
  .audio/OAudioStreamBuilder: [invalidDomain] [Generate]Generate OAudioRenderer
  schedule_service/TASK_DETECTION: [audio_detect.cpp (UpdateAudioRecord:76)] Get Audio info uid: 20020199, sessionId: 100924, State: 3, type: recorder
  .audio/OAudioRenderer: [invalidDomain] [OAudioRenderer] OAudioRenderer created!
  ```
2. The audio stream status is abnormal.
  Search for the **StreamClientState** keyword to obtain the start/stop status, ID, and audio stream type (see [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage)) of the audio stream.
  ```
  09-23 18:02:33.551 18585 20466 I C02B83/appName/AudioRenderer: [Create]StreamClientState for Renderer::Create. content: 0, usage: 10, flags: 0, uid: -1
  09-23 18:02:33.551 18585 20466 I C02B83/appName/AudioRenderer: [SetParams]StreamClientState for Renderer::SetParams.
  09-23 18:02:33.551   778  2567 I C02B87/audio_server/AudioRouterCenter: [fetchOutputDevices]streamUsage 10 clientUID -1 start fetch device
  09-23 18:02:33.551   778  2567 E C02B12/audio_server/ExtRouterManager: [invalidDomain][FetchOutputDevices]activeRouter is nullptr
  ```
  ```
  09-23 18:02:33.566 18585 20466 I C02B83/appName/AudioRenderer: [Start]StreamClientState for Renderer::Start: id: 100204, streamType: 14, interruptMode: 0
  09-23 18:02:33.566   778  2567 I C02B87/audio_server/AudioInterruptService: [ActivateAudioInterrupt]sessionId: 100204 pid: 18585 streamType: 14 usage: 10 source: -1
  ```
3. The focus conflict causes interruption.
  Search for the **ActivateAudioInterrupt** keyword to obtain the logs related to the audio stream focus preemption. The logs contain key information such as **forceType** and **hintType**.
  - forceType: audio interruption type, indicating whether the interruption is forcibly performed by the system.
  - hintType: audio interruption hint, indicating the specific operation to be performed on the audio stream based on the focus policy.
  For details about the audio interruption events, see [InterruptEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#interruptevent9).
  ```
  6\2\hilog\hilog.271.20240605-174147.txt (12 hits)
  -05 17:41:49.394 49093 49126 I C02B12/AudioRenderer: [Start]AudioRenderer::Start id: 100106
  -05 17:41:49.394  1209 23126 I C02B12/AudioFramework: [ActivateAudioInterrupt] sessionId: 100106 pid: 49093 streamType: 1 usage: 1 source: -1
  -05 17:41:49.395  1209 23126 I C02B12/AudioPolicyService: [SetAudioScene] SetAudioScene: 0
  -05 17:41:49.395  1209 23126 I C02B12/AudioPolicyService: [SetAudioScene] SetAudioScene: 0
  -05 17:41:49.396  1209  1369 I C02B12/AudioPolicyServerHandler: [HandleFocusInfoChangeEvent] HandleFocusInfoChangeEvent focusInfoList: 1
  -05 17:41:49.396   337 61659 W C02B12/AudioServer: [SetAudioScene] Capturer is not initialized.
  -05 17:41:49.396   337 61659 I C02B12/AudioRendererSinkInner: [SetAudioScene] SetAudioScene scene: 0, device: 2
  -05 17:41:49.396   337 61659 I C02B12/AudioRendererSinkInner: [SetAudioScene] SetAudioScene scene: 0, device: 2
  ......
  6\2\hilog\hilog.271.20240605-174147.txt (19 hits)
  -05 17:42:03.694 50587 50775 I CO2B12/AudioRenderer: [Start]AudioRenderer::Start id: 100108
  -05 17:42:03.694  1209 23126 I CO2B12/AudioFramework: [ActivateAudioInterrupt]sessionid: 100108 pid: 50587 streamType: 1 usage: 1 source: -1
  -05 17:42:03.694  1209 23126 I CO2B12/AudioFramework: [SendAudioInterruptEvent]OnInterrupt for active sessionId:100108, interruptType:3, By sessionId:100108
  -05 17:42:03.694  1209 23126 I CO2B12/AudioPolicyService: [SetAudioScene] SetAudioScene: 0
  -05 17:42:03.694  1209 23126 I CO2B12/AudioPolicyService: [SetAudioScene] SetAudioScene: 0
  -05 17:42:03.694   637 59606 W CO2B12/AudioServer: [SetAudioScene]Capturer is not initialized.
  -05 17:42:03.694   637 59606 I CO2B12/AudioServerSinkInk: [SetAudioScene]SetAudioScene scene: 0, device: 2
  -05 17:42:03.694   637 59606 I CO2B12/AudioServerSinkInk: [SetAudioScene]SetAudioScene scene: 0, device: 2
  -05 17:42:03.695  1209  1369 I CO2B12/AudioServerHandler: [HandleFocusInfoChangeEvent] focusInfoList: 0
  -05 17:42:03.695 49093 49271 I CO2B12/AudioRenderer: [OnInterrupt]forceType 0, interruptType: 3
  -05 17:42:03.695  1209  1369 I CO2B12/AudioPolicyServerHandler: [HandleFocusInfoChangeEvent]HandleFocusInfoChangeEvent focusInfoList: 1
  ```
  If the focus application of the post-played audio stream fails (rejected), search for the **ActivateAudioInterrupt** keyword. The "request rejected" information is displayed.
  ```
  08-12 13:56:00.152 43923 44000 I C02B12/AudioInterruptService: [ActivateAudioInterrupt]sessionId: 100003 pid: 45948 streamType: 24 usage: 1
  08-12 13:56:00.153 43923 44000 I C02B12/AudioInterruptService: [ProcessFocusEntry]the incoming stream is rejected by sessionid:100043, pid: 49093
  08-12 13:56:00.153 43923 44000 I C02B12/AudioInterruptService: [ProcessFocusEntry]OnInterrupt for incoming sessionid: 100003, hintType: 3  
  08-12 13:56:00.153 43923 44000 E C02B12/AudioInterruptService: [ActivateAudioInterrupt]request rejected  
  08-12 13:56:00.153   983 46090 E C02BA0/CameraDaemon.ImageStream: T:0 ImageStreamRequest<371>: Enq img(6)/frame(54)/stream(1)/cnt(54)  
  08-12 13:56:00.153 45948 45985 E C02B12/AudioRenderer: [Start]ActivateAudioInterrupt failed
  ```
4. Data stream transmission is abnormal.
  Search for the **standbyCheck** or **0size is not enough** keyword to locate the data transmission exception.
  ```
  08-26 15:27:56.937  797  2128 I C02B83/audio_server/RendererInServer: [WriteData]sessionId: 100987 OHAudioBuffer 0size is not enough
  08-26 15:27:56.937  797  1010 I C02B83/audio_server/RendererInServer: [StandByCheck]sessionId:100987 standByCounter_:1 standByEnable_:false
  ```
5. The audio volume is abnormal.
  Search for the **volume** keyword to obtain the volume setting information.
  ```
  08-26 09:34:56.258   797  2128 I C02B8B/audio_server/AudioVolume: [comm]volume,sessionId:100967,volume:0.398108,volumeType:2,devClass:primary,volumeSystem:0.398108,volumeStream:1.000000,volumeApp:1.000000,isVKB:0,isMuted:F,doNotDisturbStatusVolume:1,mdmStatus:1.000000
  ```
6. The foreground and background switching is abnormal.
  Search for the **Application State change to** keyword to check whether the app is switched between the foreground and background.
  ```
  08-26 09:44:57.057   967 46258 I C01731/resource_schedule_service/SUSPEND_MSG: [a92ab245190df3d 0 0]20020294_com.example.audioRenderPlayPcm_12226, state:4
  08-26 09:44:57.057   967 46258 I C01724/resource_schedule_service/TASK_DETECTION: [a92ab245190df3d 0 0][OnAppStateChanged:639]Application State change to background, uid: 20020294, pid: 12226,bundleName: bundleName
  ```
7. The continuous task is abnormal.
  Search for the **TASK_DETECTION** keyword to check whether the audio is interrupted because the continuous task in the background is canceled. The information "Cancel continuous task" is displayed.
  ```
  08-09 09:38:27.395 913 17110 I C01724/TASK_DETECTION: backgroundModes: 2,3,
  08-09 09:38:27.395 913 17110 E C01724/TASK_DETECTION: [task_detection_manager.cpp(CheckUidStateInner:706)]new task 20020092_EntryAbility_6487 use nothing, Cancel continuous task
  08-09 09:38:27.396 1082 1224 I C01711/CONTINUOUS_TASK: [bg_continuous_task_mgr.cpp(HandleStopContinuousTask):934] StopContinuousTask taskType: 0, key 20020092_EntryAbility_6487
  ```

#### Typical Cases

#### Background Music Interrupted Due to Focus Conflicts

**Scenario**

When music playback is started and then navigation is used, the navigation sound interrupts the music playback. Manually start music playback again and switch back to the navigation app to continue navigation. It is found that the music playback is interrupted again.

**Analysis**

1. No problem is found in StreamClientState (the audio stream status) and volume.
2. This problem is caused by the interruption of audio streams between different apps. Therefore, you can focus on analyzing the focus conflict. Search for the keyword ActivateAudioInterrupt in the log.
  ```
  02-17 07:42:04.140 1310 1310 I C02B12/AudioFramework: [audio_policy_server.cpp] [ActivateAudioInterrupt]ActivateAudioInterrupt: sessionID: 100032, streamType: 21, streamUsage: 13, sourceType: -1, pid: 58008
  ```
  ```
  02-17 07:42:04.142 1527 16329 I C02B12/AudioFramework: [audio_renderer.cpp] [OnInterrupt]forceType 0,hintType:4
  ```

The preceding information shows the process of the navigation sound requesting the focus. **streamUsage: 13 (STREAM_USAGE_NAVIGATION = 13)** indicates the audio output stream in the navigation scenario. **hintType: 4 (INTERRUPT_HINT_DUCK = 4)** indicates that the audio ducking starts and the music playback volume is lowered.

```
02-17 07:42:07.064 1310 47758 I C02B12/AudioFramework: [audio_policy_server.cpp] [ActivateAudioInterrupt]ActivateAudioInterrupt::sessionID: 89, streamType: 1, streamUsage: 1, sourceType: -1, pid: 58008
```

The process whose PID is 58008 also interrupts the audio stream of the music type (streamUsage: 1, STREAM_USAGE_MUSIC = 1). The audio stream started later causes the audio stream of the current music type to stop. As a result, the music playback is interrupted.

#### No Sound Due to Abnormal Audio Data Streams

**Scenario**

The app suddenly has no sound during video playback, and the audio automatically recovers after a period of time.

**Analysis**

1. No problem is found in StreamClientState (the audio stream status) and volume.
2. If the StandbyCheck or 0size is not enough keyword is found in the log, the app may not have sent data to the audio framework during this period.
  ```
  08-26 09:34:56.568   797  2128 I C02B83/audio_server/RendererInServer: [WriteData]sessionId: 100967 OHAudioBuffer 0size is not enough
  08-26 09:34:56.568  3079  3079 I A00F00/.../61012446: ResourcePackageBusinessHandler: resId:ai_suggestion_hmos_layout,domain:AIBusinessHMOS
  08-26 09:34:56.568  2964  2964 I A01B01/com.ohos.sceneboard/HOME: [a92ab342c086567 222d75c 397c514]BaseServiceStub: [PhoneDesktopProviderServiceStub]-onRemoteMessageRequest called code = 1, isSupportSegments = true, isRawDataBuffer = false
  08-26 09:34:56.568   797  1010 I C02B83/audio_server/RendererInServer: [StandByCheck]sessionId:100967 standByCounter_:0 standByEnable_:false
  ```
3. If data reading is abnormal, you can use the visualized PCM dump data to prove that the data sent by the app is incorrect. As shown in the following figure, there is a period of silence in the PCM audio data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/9DteB8f2QtCRGcYiU-0myw/en-us_image_0000002795564236.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6FB2146BBA345EF6690251ABE4D3A3BCC7D543D375043A9BF324A7B02E4BABD)

#### No Sound Due to Abnormal Release of AudioRenderer

**Scenario**

After the app redirects from the video page to a new video page and then returns to the original video page, no sound is played.

**Analysis**

1. Search for the StreamClientState keyword. It is found that audio stream 1 is paused after being played for 10 seconds. When audio stream 2 is switched to and then switched back to audio stream 1, audio stream 1 is released. As a result, no sound is played during video playback.
  ```
  09-23 16:23:31.048 51758 51856 I C02B83/appName/AudioRenderer: [Create]StreamClientState for Renderer::Create. content: 2, usage: 1, flags: 0, uid: -1
  09-23 16:23:31.048 51758 51856 I C02B83/appName/AudioRenderer: [SetParams]StreamClientState for Renderer::SetParams
  09-23 16:23:31.061 51758 51860 I C02B83/appName/AudioRenderer: [Start]StreamClientState for Renderer::Start. id: 100191, streamType: 1, interruptMode: 0
  09-23 16:23:41.139 51758 51860 I C02B83/appName/AudioRenderer: [Pause]StreamClientState for Renderer::Pause. id: 100191
  09-23 16:23:41.157 51758 51951 I C02B83/appName/AudioRenderer: [Create]StreamClientState for Renderer::Create. content: 2, usage: 1, flags: 0, uid: -1
  09-23 16:23:41.157 51758 51951 I C02B83/appName/AudioRenderer: [SetParams]StreamClientState for Renderer::SetParams
  09-23 16:23:41.193 51758 51954 I C02B83/appName/AudioRenderer: [Start]StreamClientState for Renderer::Start. id: 100192, streamType: 1, interruptMode: 0
  09-23 16:23:50.860 51758 51758 I C02B83/appName/AudioRenderer: [Stop]StreamClientState for Renderer::Stop. id: 100192
  09-23 16:23:51.040 51758 51758 I C02B83/appName/AudioRenderer: [Release]StreamClientState for Renderer::Release. id: 100192
  09-23 16:23:51.043 51758 51758 I C02B83/appName/AudioRenderer: [Release]StreamClientState for Renderer::Release. id: 100191
  ```
2. In addition, you can use trace logs to further prove that the AudioRenderer instance is abnormally released (this is optional).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5c/v3/ItzFTB_TS7-yz44UJAqiIQ/en-us_image_0000002795404296.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=A11F005509F6FC2430A9B701B0AF2810DFECAC5BC5ED53D86DE5DA100A46DB47)

#### No Sound After Device Switching Due to Focus Conflicts

**Scenario**

In an audio and video meeting scenario, the speaker is turned on when the remote audio stream is pulled. However, the sound of the remote user cannot be heard.

**Analysis**

For device switching exceptions, search for the **AudioScene** keyword to view the device switching process. Search for the **StreamClientState** and **ActivateAudioInterrupt** keywords for comprehensive analysis. The analysis shows that the pulled remote audio stream (sessionID: 100003, pid: 45948, streamType: 24, usage: 17) conflicts with the current audio stream (sessionID: 100043, pid: 43239, streamType: 24, usage: 17). The app with PID 43239 rejects the focus request of the remote audio stream. As a result, no sound is played after the speaker is turned on.

The log is as follows:

```
D:\temp\20240815\3_Speaker-on-reject log\hilog.616.20240812-135450 (13 hits)
Line 2212: 08-12 13:54:51.636 43308 43308 I C02B12/NapiAudioManager: [GetAudioSceneSync]GetRenderRateSync
Line 4169: 08-12 13:54:52.215 43923 43995 I C02B12/AudioInterruptService: [ActivateAudioInterrupt] sessionid: 100043 pid: 43239 streamType: 24 usage: 17 source: -1
Line 4175: 08-12 13:54:52.215 43923 43995 I C02B12/AudioPolicyService: [SetAudioScene] Set audio scene start 3
Line 4187: 08-12 13:54:52.215 43923 43944 I C02B12/AudioPolicyServerHandler: [HandleFocusInfoChangeEvent] HandleFocusInfoChangeEvent focusInfoList :1
Line 4239: 08-12 13:54:52.221 43923 43995 W C02B12/AudioServer: [SetAudioScene] Capturer is not initialized.
Line 4240: 08-12 13:54:52.221 43923 43995 I C02B12/AudioRendererSinkInner: [SetAudioScene] SetAudioScene scene: 3, device: 2
......
```

```
D:\temp\20240815\3_Speaker-on-reject log\hilog.617.20240812-135501 (6 hits)
Line 11723: 08-12 13:55:05.267 44194 44194 I C02B12/NapiAudioManager: [GetAudioSceneSync]GetRenderRateSync
Line 11824: 08-12 13:55:05.277 43923 43946 I C02B12/AudioRendererSinkInner: [SetAudioScene] SetAudioScene scene: 3, device: 1
Line 11824: 08-12 13:55:05.277 43923 43946 I C02B12/AudioRendererSinkInner: [SetAudioScene] SetAudioScene scene: 3, device: 1
Line 12859: 08-12 13:55:05.514 44194 44194 I C02B12/NapiAudioManager: [GetAudioSceneSync]GetRenderRateSync
Line 12895: 08-12 13:55:05.517 44194 44194 I C02B12/NapiAudioManager: [GetAudioSceneSync]GetRenderRateSync
Line 12933: 08-12 13:55:05.522 44194 44194 I C02B12/NapiAudioManager: [GetAudioSceneSync]GetRenderRateSync
```

```
D:\temp\20240815\3_Speaker-on-reject log\hilog.618.20240812-135546 (23 hits)
......
Line 15423: 08-12 13:56:00.152 45948 45985 I C02B12/AudioRenderer: [Start] StreamClientState for Renderer::Start. id: 100003, streamType: 24, interruptMode: 0
Line 15424: 08-12 13:56:00.152 43923 44000 I C02B12/AudioInterruptService: [ActivateAudioInterrupt] sessionid: 100003 pid: 45948 streamType: 24 usage: 17 source: -1
Line 15425: 08-12 13:56:00.153 43923 44000 I C02B12/AudioInterruptService: [ProcessFocusEntry] the incoming stream is rejected by sessionid:100043, pid:43239
Line 15426: 08-12 13:56:00.153 43923 44000 I C02B12/AudioInterruptService: [ProcessFocusEntry]OnInterrupt for incoming sessionid: 100003, hintType: 3
Line 15427: 08-12 13:56:00.153 43923 44000 E C02B12/AudioInterruptService: [ActivateAudioInterrupt] request rejected
Line 15429: 08-12 13:56:00.153 45948 45985 E C02B12/AudioInterruptService: [ActivateAudioInterrupt] Failed
```
