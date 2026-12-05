---
title: "Recording Formatted Audio Using AVRecorder (C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-base-on-avrecorder
fileName: bpta-audio-record-base-on-avrecorder
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:20"
---
# Recording Formatted Audio Using AVRecorder (C++)

#### Overview

**AVRecorder** provides native APIs to quickly record audio in formats such as M4A and MP3. This topic describes how to use **AVRecorder** to record formatted audio in C/C++ in common scenarios of mainstream audio recording apps, and guides you to implement basic recording.

The following figure shows the effect of recording formatted audio using **AVRecorder** (C++).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/Ss3EvSMHSNG8DqzJ758YPw/en-us_image_0000002824005645.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C332DC0C524FCB705E24345791C5FDB79CC01C9AB97F9E75322D3EFC2586AAD)

This topic covers the following content:

[Basic recording](#section20569101215108): describes how to start, pause, and stop formatted audio recording based on **AVRecorder** in C/C++.

#### Basic Recording

#### How to Implement

In addition to the ArkTS version, HarmonyOS also provides **AVRecorder** in C/C++ for end-to-end audio recording, including audio data capture, audio encoding, and audio file encapsulation. The functionalities and development process of **AVRecorder** in C/C++ are basically the same as those in ArkTS.

**Figure 1**AVRecorder-based audio recording status change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/I52DUHohQpalXfttCMpBvA/en-us_image_0000002823965657.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=FAB8938F5D11EFE5BE326453A99E66FFD720E794F162AA1C070A6972FF219629)

#### How to Develop

1. Link the dynamic libraries such as **libavrecorder.so** and **libnative_media_core.so** in the CMake script.

```
target_link_libraries(entry PUBLIC libace_napi.z.so libavrecorder.so libnative_media_core.so libhilog_ndk.z.so)
```

2. Configure **AVRecorder** on the native side.

- Create an OH_AVRecorder_Config object and set audio recording parameters, including the audio sampling rate, audio format, and sampling channel.
- Set audio recording callbacks as required, for example, the error callback OH_AVRecorder_SetErrorCallback().
- Call the OH_AVRecorder_Prepare() API to put AVRecorder into the prepare state.

```
// Set AVRecorder Config
void SetConfig(OH_AVRecorder_Config &config) {
    config.audioSourceType = AVRECORDER_MIC;
    // Set media config
    config.profile.audioBitrate = 96000; // Set audio bitrate
    config.profile.audioChannels = 2; // Set audio channels
    config.profile.audioCodec = AVRECORDER_AUDIO_MP3; // Set audio codec
    config.profile.audioSampleRate = 48000; // Set audio sampleRate
    config.profile.fileFormat = AVRECORDER_CFT_MP3; // Set fileFormat
    config.fileGenerationMode = AVRECORDER_APP_CREATE; // Set FileGenerationMode
}

// Prepare AVRecorder
napi_value AVRecorder::PrepareAVRecorder(napi_env env, napi_callback_info info) {
    size_t argc = 1;
    napi_value args[1] = {nullptr};
    napi_get_cb_info(env, info, &argc, args, nullptr, nullptr);
    
    napi_get_value_int32(env, args[0], &g_outputFd);
    if (g_outputFd <= 0) {
        napi_value res;
        napi_create_int32(env, -1, &res);
        return res;
    }
    OH_LOG_INFO(LOG_APP, "PrepareAVRecorder in!");
    g_avRecorder = OH_AVRecorder_Create();
    OH_LOG_INFO(LOG_APP, "AVRecorder Create ok! g_avRecorder: %{public}p", g_avRecorder);
    if (g_avRecorder == nullptr) {
        OH_LOG_ERROR(LOG_APP, "AVRecorder Create failed!");
    }
    OH_AVRecorder_Config *config = new OH_AVRecorder_Config();
    SetConfig(*config);

    // Set url
    std::string fileUrl = "fd://" + std::to_string(g_outputFd);
    config->url = const_cast<char *>(fileUrl.c_str());
    OH_LOG_INFO(LOG_APP, "config.url is: %s", const_cast<char *>(fileUrl.c_str()));

    // Set State Callback
    OH_AVRecorder_SetStateCallback(g_avRecorder, OnStateChange, nullptr);
    // Set Error Callback
    OH_AVRecorder_SetErrorCallback(g_avRecorder, OnError, nullptr);
    // Set recorder configuration
    OH_AVRecorder_SetWillMuteWhenInterrupted(g_avRecorder, true);
    
    // Prepare
    int result = OH_AVRecorder_Prepare(g_avRecorder, config);
    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Prepare failed %{public}d", result);
    }
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

3. Start audio recording.

```
// Start AVRecorder
napi_value AVRecorder::StartAVRecorder(napi_env env, napi_callback_info info) {
    (void)info;
    OH_LOG_INFO(LOG_APP, " g_avRecorder start: %{public}p", g_avRecorder);
    int result = OH_AVRecorder_Start(g_avRecorder);
    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Start failed %{public}d", result);
    }
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

4. Pause audio recording.

```
// Pause AVRecorder
napi_value AVRecorder::PauseAVRecorder(napi_env env, napi_callback_info info) {
    (void)info;
    int result = OH_AVRecorder_Pause(g_avRecorder);
    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Pause failed %{public}d", result);
    }
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

5. Resume audio recording.

```
// Resume AVRecorder
napi_value AVRecorder::ResumeAVRecorder(napi_env env, napi_callback_info info) {
    (void)info;
    int result = OH_AVRecorder_Resume(g_avRecorder);
    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Resume failed %{public}d", result);
    }
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

6. Stop audio recording.

```
// Stop AVRecorder
napi_value AVRecorder::StopAVRecorder(napi_env env, napi_callback_info info) {
    (void)info;
    int result = OH_AVRecorder_Stop(g_avRecorder);
    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Stop failed %{public}d", result);
    }
    close(g_outputFd);
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

7. Release audio recording resources.

```
// Release AVRecorder
napi_value AVRecorder::ReleaseAVRecorder(napi_env env, napi_callback_info info) {
    (void)info;
    if (g_avRecorder == nullptr) {
        OH_LOG_ERROR(LOG_APP, " g_avRecorder is nullptr!");
        napi_value res;
        napi_create_int32(env, AV_ERR_INVALID_VAL, &res);
        return res;
    }

    int result = OH_AVRecorder_Release(g_avRecorder);
    g_avRecorder = nullptr;

    if (result != AV_ERR_OK) {
        OH_LOG_ERROR(LOG_APP, " AVRecorder Release failed %{public}d", result);
    }
    napi_value res;
    napi_create_int32(env, result, &res);
    return res;
}
```

#### FAQs

#### How to set the mute interruption mode?

Call the [OH_AVRecorder_SetWillMuteWhenInterrupted()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-h#oh_avrecorder_setwillmutewheninterrupted) API to set the mute interruption mode.

#### How to set echo cancellation?

Set [OH_AVRecorder_AudioSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avrecorder-base-h#oh_avrecorder_audiosourcetype) to **AVRECORDER_VOICE_COMMUNICATION**.

#### Sample Code

- Recording Audio Using AVRecorder (C++)
