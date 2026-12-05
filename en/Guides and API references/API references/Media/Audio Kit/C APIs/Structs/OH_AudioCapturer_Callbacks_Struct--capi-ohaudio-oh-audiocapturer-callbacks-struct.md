---
title: "OH_AudioCapturer_Callbacks_Struct"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturer-callbacks-struct
fileName: capi-ohaudio-oh-audiocapturer-callbacks-struct
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Structs"
updated: "2026-12-02 11:54:40"
---
# OH_AudioCapturer_Callbacks_Struct

```
typedef struct OH_AudioCapturer_Callbacks_Struct {...} OH_AudioCapturer_Callbacks;
```

#### Overview

Describes a pointer to the callbacks related to an audio capturer.

To avoid unexpected behavior, ensure that every member variable of the struct is initialized by a custom callback method or a null pointer when setting the audio callback functions. For details, see [(Recommended) Using OHAudio for Audio Recording (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/using-ohaudio-for-recording).

**Since**: 10

**Deprecated from**: 20

**Substitute**

Use the following callback types for substitute:

[OH_AudioCapturer_OnReadDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_onreaddatacallback), [OH_AudioCapturer_OnDeviceChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_ondevicechangecallback), [OH_AudioCapturer_OnInterruptCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_oninterruptcallback), and [OH_AudioCapturer_OnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_onerrorcallback).

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

**Header file**: [native_audiostream_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h)

#### Summary

#### Member Functions

| Name | Description |
| --- | --- |
| [int32_t (*OH_AudioCapturer_OnReadData)(OH_AudioCapturer* capturer,void* userData,void* buffer,int32_t length)](#oh_audiocapturer_onreaddata) | Defines a function pointer to the callback function used to read audio data. |
| [int32_t (*OH_AudioCapturer_OnStreamEvent)(OH_AudioCapturer* capturer,void* userData,OH_AudioStream_Event event)](#oh_audiocapturer_onstreamevent) | Defines a function pointer to the callback function used to process audio recording stream events. |
| [int32_t (*OH_AudioCapturer_OnInterruptEvent)(OH_AudioCapturer* capturer,void* userData,OH_AudioInterrupt_ForceType type,OH_AudioInterrupt_Hint hint)](#oh_audiocapturer_oninterruptevent) | Defines a function pointer to the callback function used to process audio recording interruption events. |
| [int32_t (*OH_AudioCapturer_OnError)(OH_AudioCapturer* capturer, void* userData, OH_AudioStream_Result error)](#oh_audiocapturer_onerror) | Defines a function pointer to the callback function used to process audio recording errors. |

#### Member Function Description

No enumerated values are defined as the return values of the following callbacks. In the current version, no processing specific to the return value is provided. To support expansion in later versions, the default value **0** is used.

#### OH_AudioCapturer_OnReadData()

```
int32_t (*OH_AudioCapturer_OnReadData)(OH_AudioCapturer* capturer,void* userData,void* buffer,int32_t length)
```

**Description**

Defines a function pointer to the callback function used to read audio data.

The callback function is used only to read audio data. Do not call AudioCapturer APIs in it.

**Since**: 10

**Deprecated from**: 20

**Substitute**: [OH_AudioCapturer_OnReadDataCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_onreaddatacallback)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturerstruct)* capturer | Pointer to an audio capturer instance, which is created by calling [OH_AudioStreamBuilder_GenerateCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_generatecapturer). |
| void* userData | Pointer to the data storage area customized by the application. |
| void* buffer | Pointer to the captured data storage area, which is used by the application to read captured data. |
| int32_t length | Length of the buffer. |

#### OH_AudioCapturer_OnStreamEvent()

```
int32_t (*OH_AudioCapturer_OnStreamEvent)(OH_AudioCapturer* capturer,void* userData,OH_AudioStream_Event event)
```

**Description**

Defines a function pointer to the callback function used to process audio recording stream events.

**Since**: 10

**Deprecated from**: 20

**Substitute**: [OH_AudioCapturer_OnDeviceChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_ondevicechangecallback)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturerstruct)* capturer | Pointer to an audio capturer instance, which is created by calling [OH_AudioStreamBuilder_GenerateCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_generatecapturer). |
| void* userData | Pointer to the data storage area customized by the application. |
| [OH_AudioStream_Event](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_event) event | Audio event. |

#### OH_AudioCapturer_OnInterruptEvent()

```
int32_t (*OH_AudioCapturer_OnInterruptEvent)(OH_AudioCapturer* capturer,void* userData,OH_AudioInterrupt_ForceType type,OH_AudioInterrupt_Hint hint)
```

**Description**

Defines a function pointer to the callback function used to process audio recording interruption events.

**Since**: 10

**Deprecated from**: 20

**Substitute**: [OH_AudioCapturer_OnInterruptCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_oninterruptcallback)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturerstruct)* capturer | Pointer to an audio capturer instance, which is created by calling [OH_AudioStreamBuilder_GenerateCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_generatecapturer). |
| void* userData | Pointer to the data storage area customized by the application. |
| [OH_AudioInterrupt_ForceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiointerrupt_forcetype) type | Type of force that causes audio interruption. |
| [OH_AudioInterrupt_Hint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiointerrupt_hint) hint | Hint provided along with audio interruption. |

#### OH_AudioCapturer_OnError()

```
int32_t (*OH_AudioCapturer_OnError)(OH_AudioCapturer* capturer, void* userData, OH_AudioStream_Result error)
```

**Description**

Defines a function pointer to the callback function used to process audio recording errors.

**Since**: 10

**Deprecated from**: 20

**Substitute**: [OH_AudioCapturer_OnErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_onerrorcallback)

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiocapturerstruct)* capturer | Pointer to an audio capturer instance, which is created by calling [OH_AudioStreamBuilder_GenerateCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostreambuilder-h#oh_audiostreambuilder_generatecapturer). |
| void* userData | Pointer to the data storage area customized by the application. |
| [OH_AudioStream_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_result) error | Audio recording error result, which may be **AUDIOSTREAM_ERROR_INVALID_PARAM**, **AUDIOSTREAM_ERROR_ILLEGAL_STATE**, or **AUDIOSTREAM_ERROR_SYSTEM**. |
