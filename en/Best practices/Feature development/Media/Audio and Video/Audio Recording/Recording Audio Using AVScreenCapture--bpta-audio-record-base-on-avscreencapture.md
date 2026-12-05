---
title: "Recording Audio Using AVScreenCapture"
source: https://developer.huawei.com/consumer/en/doc/doccenter-feature-dev/bpta-audio-record-base-on-avscreencapture
fileName: bpta-audio-record-base-on-avscreencapture
lang: en
section: "Best practices > Feature development > Media > Audio and Video > Audio Recording"
updated: "2026-11-23 13:49:21"
---
# Recording Audio Using AVScreenCapture

#### Overview

**AVScreenCapture** can capture and record the audio played on the device or captured by the microphone. This topic describes how to use **AVScreenCapture** to record audio in common scenarios of mainstream audio recording apps, and guides you to implement basic recording.

The following figure shows the effect of recording audio using **AVScreenCapture**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/1Pl927vGTn-z0FD36IPCFw/en-us_image_0000002795564574.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130733Z&HW-CC-Expire=31536000000&HW-CC-Sign=757C6585C30253D3043B22D82F6DB6CE407C93DBD357CA096365C2219F6DC8BC)

This topic covers the following content:

[Basic recording](#section20569101215108): describes how to start and stop audio recording using **AVScreenCapture** in C/C++.

#### Basic Recording

#### How to Implement

You can call the APIs of the [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/media-kit-intro#avscreencapture) module on the C/C++ side to implement screen recording, and capture audio and video source data such as in-device audio and microphone input. **AVScreenCapture** supports standalone audio file recording in M4A format. The key process includes starting recording, stopping recording, and releasing resources.

#### How to Develop

1. Link the dynamic libraries such as **libnative_avscreen_capture.so** and **libnative_media_core.so** in the CMake script.

```
target_link_libraries(entry PUBLIC libace_napi.z.so libace_ndk.z.so libjsvm.so libhilog_ndk.z.so libnative_avscreen_capture.so libuv.so libnative_media_core.so)
```

2. Set audio recording parameters.

- Set the video recording parameters OH_VideoInfo, including OH_VideoCaptureInfo and OH_VideoEncInfo.

**AVScreenCapture** is used for screen recording. When **videoFrameWidth** and **videoFrameHeight** in **OH_VideoCaptureInfo** are set to **0**, **AVScreenCapture** ignores video parameters and does not record screen data.

- Set audio parameters OH_AudioInfo, including OH_AudioCaptureInfo and OH_AudioEncInfo.

```
// Configuration parameters
void AVScreenCapture::SetConfig(OH_AVScreenCaptureConfig &config) {
    OH_RecorderInfo recorderInfo;
    recorderInfo.fileFormat = OH_ContainerFormatType::CFT_MPEG_4A;
    // Config VideoCaptureInfo
    OH_VideoCaptureInfo videoCapInfo = {
        .videoFrameWidth = 0, .videoFrameHeight = 0, .videoSource = OH_VIDEO_SOURCE_SURFACE_RGBA};
    // Config VideoEncInfo
    OH_VideoEncInfo videoEncInfo = {
        .videoCodec = OH_VideoCodecFormat::OH_H264, .videoBitrate = 2000000, .videoFrameRate = 30};
    // Config VideoInfo
    OH_VideoInfo videoInfo = {.videoCapInfo = videoCapInfo, .videoEncInfo = videoEncInfo};

    // Config Mic Capture Info
    OH_AudioCaptureInfo micCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_MIC};
    // Config inner Capture Info
    OH_AudioCaptureInfo innerCapInfo = {.audioSampleRate = 48000, .audioChannels = 2, .audioSource = OH_ALL_PLAYBACK};
    // Config Audio Encoder Info
    OH_AudioEncInfo audioEncInfo = {.audioBitrate = 96000, .audioCodecformat = OH_AudioCodecFormat::OH_AAC_LC};
    // Config Audio Info
    OH_AudioInfo audioInfo = {.micCapInfo = micCapInfo, .innerCapInfo = innerCapInfo, .audioEncInfo = audioEncInfo};

    config.captureMode = OH_CAPTURE_HOME_SCREEN; // screen capture mode
    config.dataType = OH_CAPTURE_FILE; // data type
    config.audioInfo = audioInfo; // audio info
    config.videoInfo = videoInfo; // video info
    config.recorderInfo = recorderInfo; // recorder info
}
```

3. Start audio recording.

- After calling OH_AVScreenCapture_Create() to create a recording object, initialize the object by configuring OH_AVScreenCaptureConfig.
- Then, call OH_AVScreenCapture_StartScreenRecording() to start audio recording.

```
OH_AVSCREEN_CAPTURE_ErrCode AVScreenCapture::StartScreenCaptureToFile(int32_t outputFd) {
    if (avScreenCapture != nullptr) {
        StopScreenCaptureRecording(avScreenCapture);
        OH_AVScreenCapture_Release(avScreenCapture);
    }
    avScreenCapture = OH_AVScreenCapture_Create();
    if (avScreenCapture == nullptr) {
        OH_LOG_ERROR(LOG_APP, "AVScreenCapture create screen capture failed");
    }
    OH_AVScreenCaptureConfig config_;
    SetConfig(config_);
    std::string fileUrl = "fd://" + std::to_string(outputFd);
    config_.recorderInfo.url = const_cast<char *>(fileUrl.c_str());

    OH_AVScreenCapture_SetMicrophoneEnabled(avScreenCapture, true);
    OH_AVScreenCapture_SetErrorCallback(avScreenCapture, OnErrorSaveFile, nullptr);
    OH_AVScreenCapture_SetStateCallback(avScreenCapture, OnStateChangeSaveFile, nullptr);

    OH_AVSCREEN_CAPTURE_ErrCode result = OH_AVScreenCapture_Init(avScreenCapture, config_);

    if (result != AV_SCREEN_CAPTURE_ERR_OK) {
        OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture OH_AVScreenCapture_Init failed %{public}d", result);
    }
    OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture OH_AVScreenCapture_Init succ %{public}d", result);

    result = OH_AVScreenCapture_StartScreenRecording(avScreenCapture);
    if (result != AV_SCREEN_CAPTURE_ERR_OK) {
        OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture Started failed %{public}d", result);
        OH_AVScreenCapture_Release(avScreenCapture);
    }
    OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture Started succ %{public}d", result);
    isRunning = true;
    return result;
}
```

4. Stop audio recording.

```
OH_AVSCREEN_CAPTURE_ErrCode AVScreenCapture::StopScreenCaptureToFile() {
    OH_AVSCREEN_CAPTURE_ErrCode result = AV_SCREEN_CAPTURE_ERR_OPERATE_NOT_PERMIT;

    if (isRunning && avScreenCapture != nullptr) {
        OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture File Stop");
        result = OH_AVScreenCapture_StopScreenRecording(avScreenCapture);
        if (result != AV_SCREEN_CAPTURE_ERR_BASE) {
            OH_LOG_ERROR(LOG_APP,
                         "AVScreenCapture StopScreenCapture OH_AVScreenCapture_StopScreenRecording Result: %{public}d",
                         result);
        } else {
            OH_LOG_INFO(LOG_APP, "AVScreenCapture StopScreenCapture OH_AVScreenCapture_StopScreenRecording");
        }
        result = OH_AVScreenCapture_Release(avScreenCapture);
        if (result != AV_SCREEN_CAPTURE_ERR_BASE) {
            OH_LOG_ERROR(LOG_APP, "AVScreenCapture StopScreenCapture OH_AVScreenCapture_Release: %{public}d", result);
        } else {
            OH_LOG_INFO(LOG_APP, "AVScreenCapture OH_AVScreenCapture_Release success");
        }
        isRunning = false;
        avScreenCapture = nullptr;
    }
    return result;
}
```

5. Release audio recording resources.

```
void AVScreenCapture::ReleaseAVScreenCapture(struct OH_AVScreenCapture *capture) {
    StopScreenCaptureRecording(capture);
    if (capture != nullptr) {
        OH_LOG_INFO(LOG_APP, "AVScreenCapture ScreenCapture ReleaseSCInstanceWorker S");
        OH_AVScreenCapture_Release(capture);
        isRunning = false;
        avScreenCapture = nullptr;
    }
}
```

#### Sample Code

- Recording Audio Using AVScreenCapture (C++)
