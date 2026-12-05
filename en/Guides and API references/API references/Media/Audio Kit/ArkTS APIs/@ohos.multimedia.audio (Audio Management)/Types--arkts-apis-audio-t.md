---
title: "Types"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t
fileName: arkts-apis-audio-t
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:35"
---
# Types

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### AudioRendererChangeInfoArray9+

type AudioRendererChangeInfoArray = Array<Readonly<AudioRendererChangeInfo>>

Defines an AudioRendererChangeInfo array, which is read-only.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Type | Description |
| --- | --- |
| Array<Readonly<AudioRendererChangeInfo>> | An [AudioRendererChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendererchangeinfo9) array, which is read-only. |

#### AudioCapturerChangeInfoArray9+

type AudioCapturerChangeInfoArray = Array<Readonly<AudioCapturerChangeInfo>>

Defines an AudioCapturerChangeInfo array, which is read-only.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

| Type | Description |
| --- | --- |
| Array<Readonly<AudioCapturerChangeInfo>> | An [AudioCapturerChangeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiocapturerchangeinfo9) array, which is read-only. |

#### AudioEffectInfoArray10+

type AudioEffectInfoArray = Array<Readonly<AudioEffectMode>>

Defines an array that contains the audio effect mode corresponding to a specific audio content type (specified by **ContentType**) and audio stream usage (specified by **StreamUsage**). The [AudioEffectMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioeffectmode10) array is read-only.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Type | Description |
| --- | --- |
| Array<Readonly<AudioEffectMode>> | Array that contains the audio effect mode corresponding to a specific audio content type (specified by **ContentType**) and audio stream usage (specified by **StreamUsage**). The [AudioEffectMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioeffectmode10) array is read-only. |

#### AudioDeviceDescriptors

type AudioDeviceDescriptors = Array<Readonly<AudioDeviceDescriptor>>

Defines an [AudioDeviceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiodevicedescriptor) array, which is read-only.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Type | Description |
| --- | --- |
| Array<Readonly<AudioDeviceDescriptor>> | Defines an [AudioDeviceDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiodevicedescriptor) array, which is read-only. |

#### AudioRendererWriteDataCallback12+

type AudioRendererWriteDataCallback = (data: ArrayBuffer) => AudioDataCallbackResult | void

Callback function type used for writing data to the audio renderer. After the callback function ends, the audio service places the data pointed to by data into a queue to wait for playback. Therefore, do not modify the data pointed to by data again outside the callback, and ensure that data is filled with the data to be played; otherwise, noise may occur during audio playback.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | ArrayBuffer | Yes | Data to be written to the buffer. |

**Return value**

| Type | Description |
| --- | --- |
| [AudioDataCallbackResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiodatacallbackresult12) \| void | If **void** or **AudioDataCallbackResult.VALID** is returned, the data is valid and the audio data is played. If **AudioDataCallbackResult.INVALID** is returned, the data is invalid and the audio data is not played. |

#### DeviceTypeArray

type DeviceTypeArray = Array<DeviceType>

Defines the device type, which is a [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicetype) array.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Multimedia.Audio.Device

| Type | Description |
| --- | --- |
| Array< [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicetype)> | DeviceType array. |
