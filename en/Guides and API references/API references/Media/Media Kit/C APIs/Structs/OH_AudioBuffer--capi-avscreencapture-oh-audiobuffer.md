---
title: "OH_AudioBuffer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture-oh-audiobuffer
fileName: capi-avscreencapture-oh-audiobuffer
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Structs"
updated: "2026-12-02 11:54:41"
---
# OH_AudioBuffer

```
typedef struct OH_AudioBuffer {...} OH_AudioBuffer
```

#### Overview

Defines the audio buffer data and its attributes such as the size, type, and timestamp.

During screen capture, this struct is filled with data by the system through the audio data callback. You can read the recorded audio frame data and its timestamp from this struct for subsequent audio processing or encoding. This struct is applicable to scenarios where the audio frame data needs to be obtained during screen capture.

**Since**: 10

**Related module**: [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture)

**Header file**: [native_avscreen_capture_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint8_t *buf | Pointer to the audio buffer memory. The memory is allocated and released by the system. You do not need to manually manage it. The audio buffer is used to store the recorded audio sample data in the format of original PCM byte stream. The data length needs to be determined based on this parameter and the **size** field. |
| int32_t size | Size of the audio buffer memory, in bytes. It indicates the length of the audio data pointed to by the **buf** pointer. The value must be greater than or equal to 0 and is filled by the system. If the value is negative, an error is reported. |
| int64_t timestamp | Timestamp of the audio buffer, in ns, indicating the time position of the audio frame. |
| [OH_AudioCaptureSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_audiocapturesourcetype) type | Type of the audio capture source. The value is determined by [OH_AudioCaptureSourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-base-h#oh_audiocapturesourcetype) configured in **OH_AudioCaptureInfo**. |
