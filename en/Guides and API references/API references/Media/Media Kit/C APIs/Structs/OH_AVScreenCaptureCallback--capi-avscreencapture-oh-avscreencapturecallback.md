---
title: "OH_AVScreenCaptureCallback"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-avscreencapturecallback
fileName: capi-avscreencapture-oh-avscreencapturecallback
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AVScreenCaptureCallback

```
typedef struct OH_AVScreenCaptureCallback {...} OH_AVScreenCaptureCallback
```

#### Overview

Defines all the asynchronous callback function pointers of an **OH_AVScreenCapture** instance. To ensure the normal running of **OH_AVScreenCapture**, the app must register the instance of this struct with the **OH_AVScreenCapture** instance to process the information reported by the callback functions. This callback set is used to monitor errors and the generation of audio and video data during screen capture. It is applicable to scenarios where screen capture data needs to be obtained and processed in real time. Through asynchronous processing, this method can effectively improve the efficiency of screen capture data processing.

Starting from API version 12, you are advised to use [OH_AVScreenCapture_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencapture_onerror) and [OH_AVScreenCapture_OnBufferAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencapture_onbufferavailable) instead.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OH_AVScreenCaptureOnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencaptureonerror) onError | Callback triggered when an error occurs during screen capture, such as missing permissions or encoding errors. You can retry the operation or notify the user based on the error type. You need to register the struct instance that contains the callback with the **OH_AVScreenCapture** instance before receiving the error message reported using the callback. For details about the error codes, see [OH_AVSCREEN_CAPTURE_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-errors-h#oh_avscreen_capture_errcode). Starting from API version 12, you are advised to use [OH_AVScreenCapture_OnError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencapture_onerror) instead. |
| [OH_AVScreenCaptureOnAudioBufferAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencaptureonaudiobufferavailable) onAudioBufferAvailable | Callback triggered when data is available in the audio buffer during screen capture. You can obtain the audio buffer data in this callback for audio capture, encoding, or live streaming. You need to register the struct instance that contains the callback with the **OH_AVScreenCapture** instance before receiving the audio data reported using the callback. Starting from API version 12, you are advised to use [OH_AVScreenCapture_OnBufferAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencapture_onbufferavailable) instead. |
| [OH_AVScreenCaptureOnVideoBufferAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencaptureonvideobufferavailable) onVideoBufferAvailable | Callback triggered when data is available in the video buffer during screen capture. You can obtain the video buffer data in this callback for video capture, encoding, or live streaming. You need to register the struct instance that contains the callback with the **OH_AVScreenCapture** instance before receiving the video data reported using the callback. Starting from API version 12, you are advised to use [OH_AVScreenCapture_OnBufferAvailable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_avscreencapture_onbufferavailable) instead. |
