---
title: "OH_AudioCaptureInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audiocaptureinfo
fileName: capi-avscreencapture-oh-audiocaptureinfo
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:34"
---
# OH_AudioCaptureInfo

```
typedef struct OH_AudioCaptureInfo {...} OH_AudioCaptureInfo
```

#### Overview

Describes the audio capture information.

This struct is used to configure the audio capture parameters in screen capture, including the sampling rate, number of audio channels, and audio source type. You can set the **audioSampleRate** and **audioChannels** parameters to control the quality and channel layout of the recorded audio. This API is applicable to scenarios where the system audio or microphone audio needs to be captured during screen capture.

When both **audioSampleRate** and **audioChannels** are **0**, the audio-related parameters are ignored and the audio data is not recorded.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| int32_t audioSampleRate | Audio sample rate. For details about the supported rates, see [AudioSamplingRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosamplingrate8) of Audio Kit. The unit is Hz. When both **audioSampleRate** and **audioChannels** are **0**, the audio-related parameters are ignored. |
| int32_t audioChannels | Number of audio channels. For details about the supported range, see [AudioChannel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiochannel8). When both **audioSampleRate** and **audioChannels** are **0**, the audio-related parameters are ignored. |
| [OH_AudioCaptureSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_audiocapturesourcetype) audioSource | Audio source, such as the system audio or microphone recording. For details about the options, see [OH_AudioCaptureSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_audiocapturesourcetype). |
