---
title: "OH_AudioInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audioinfo
fileName: capi-avscreencapture-oh-audioinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:35"
---
# OH_AudioInfo

```
typedef struct OH_AudioInfo {...} OH_AudioInfo
```

#### Overview

Describes the audio information.

As an audio configuration item of **OH_AVScreenCaptureConfig**, **OH_AudioInfo** contains the microphone capture information, internal recording capture information, and audio encoding information. You need to configure the microphone capture information or internal recording capture information based on the capture scenario, and configure the audio encoding information when encoding output is required. This struct is applicable to scenarios where audio data needs to be captured during screen capture.

When both the microphone audio and internal audio are captured, the values of **audioSampleRate** and **audioChannels** for the two audio streams must be the same. This is because the two audio streams will be combined into one audio stream for output. If the values are different, audio synchronization will be abnormal or the capture will fail.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AudioCaptureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audiocaptureinfo) micCapInfo | Microphone audio capture information, which is used to configure the parameters for audio capture by the microphone. |
| [OH_AudioCaptureInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audiocaptureinfo) innerCapInfo | Internal audio capture information, which is used to configure the parameters for internal audio capture. |
| [OH_AudioEncInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audioencinfo) audioEncInfo | Audio encoding information. This parameter is not required during capture of the original stream. If this parameter is not set, audio encoding is not performed by default. |
