---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i
fileName: arkts-apis-audio-i
lang: en
section: "Guides and API references > API references > Media > Audio Kit > ArkTS APIs > @ohos.multimedia.audio (Audio Management)"
updated: "2026-12-02 11:54:32"
---
# Interfaces (Others)

The initial APIs of this module are supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### AudioStreamInfo8+

Describes audio stream information.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| samplingRate | [AudioSamplingRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosamplingrate8) \| number | No | No | Sampling rate of the audio file, in Hz. [AudioSamplingRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosamplingrate8) can be passed. Since API version 26.0.0: - The **samplingRate** parameter can be of the number type. - Audio rendering extension supports sampling rates ranging from 8000 Hz to 384000 Hz, with a step of 10 Hz. The sampling rate varies according to the device type. |
| channels | [AudioChannel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiochannel8) | No | No | Number of audio channels. |
| sampleFormat | [AudioSampleFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosampleformat8) | No | No | Audio sample format. |
| encodingType | [AudioEncodingType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioencodingtype8) | No | No | Audio encoding type. |
| channelLayout11+ | [AudioChannelLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiochannellayout11) | No | Yes | Audio channel layout. The default value is **0x0**. |

#### AudioRendererInfo8+

Describes audio renderer information.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| content(deprecated) | [ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#contenttypedeprecated) | No | Yes | Audio content type. **System capability**: SystemCapability.Multimedia.Audio.Core This parameter is mandatory in API versions 8 and 9 and optional since API version 10. The default value is **CONTENT_TYPE_UNKNOWN**. This parameter is supported since API version 8 and deprecated since API version 10. You are advised to use **usage** instead. |
| usage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | No | No | Audio stream usage. **System capability**: SystemCapability.Multimedia.Audio.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| rendererFlags | number | No | No | Flags that control the renderer behavior. Set this parameter to **0**. **System capability**: SystemCapability.Multimedia.Audio.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| volumeMode19+ | [AudioVolumeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiovolumemode19) | No | Yes | Audio volume mode. The default value is **SYSTEM_GLOBAL**. **System capability**: SystemCapability.Multimedia.Audio.Volume |

#### AudioRendererOptions8+

Describes audio renderer configurations.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamInfo | [AudioStreamInfo](#audiostreaminfo8) | No | No | Audio stream information. **System capability**: SystemCapability.Multimedia.Audio.Renderer |
| rendererInfo | [AudioRendererInfo](#audiorendererinfo8) | No | No | Audio renderer information. **System capability**: SystemCapability.Multimedia.Audio.Renderer |
| privacyType10+ | [AudioPrivacyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioprivacytype10) | No | Yes | Whether the audio stream can be recorded by other applications. The default value is **0**. **System capability**: SystemCapability.Multimedia.Audio.PlaybackCapture |

#### InterruptEvent9+

Interruption event received by the application when the audio is interrupted.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| eventType | [InterruptType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interrupttype) | No | No | Whether the audio interruption has started or ended. |
| forceType | [InterruptForceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptforcetype9) | No | No | Whether the audio interruption is forcibly taken by the system or taken by an application. |
| hintType | [InterruptHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interrupthint) | No | No | Hint provided along the interruption to provide information related to the interruption event. |

#### DeviceBlockStatusInfo13+

Describes the audio device blocked status and device information.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| blockStatus | [DeviceBlockStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#deviceblockstatus13) | No | No | Blocked status of the audio device. |
| devices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | No | Device information. |

#### AudioSessionStrategy12+

Describes an audio session strategy.

**Atomic service API:** This API can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| concurrencyMode | [AudioConcurrencyMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioconcurrencymode12) | No | No | Audio concurrency mode. |

#### AudioSessionDeactivatedEvent12+

Describes the event indicating that an audio session is deactivated.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| reason | [AudioSessionDeactivatedReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosessiondeactivatedreason12) | No | No | Reason for deactivating an audio session. |

#### AudioSessionStateChangedEvent20+

Describes the event indicating that the audio session state changes.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| stateChangeHint | [AudioSessionStateChangeHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiosessionstatechangehint20) | No | No | Hint for the audio session state change. |

#### AudioRendererChangeInfo9+

Describes the audio renderer change event.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamId | number | Yes | No | Unique ID of an audio stream. |
| rendererInfo | [AudioRendererInfo](#audiorendererinfo8) | Yes | No | Audio renderer information. |
| deviceDescriptors | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | Yes | No | Audio device description. |

#### AudioCapturerChangeInfo9+

Describes the audio capturer change event.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamId | number | Yes | No | Unique ID of an audio stream. |
| capturerInfo | [AudioCapturerInfo](#audiocapturerinfo8) | Yes | No | Audio capturer information. |
| deviceDescriptors | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | Yes | No | Audio device information. |
| muted11+ | boolean | Yes | Yes | Whether the audio capturer is muted. **true** if muted, **false** otherwise. |

#### AudioDeviceDescriptor

Describes an audio device.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deviceRole | [DeviceRole](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicerole) | Yes | No | Device role. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| deviceType | [DeviceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicetype) | Yes | No | Device type. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| id9+ | number | Yes | No | Unique ID of a device. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| name9+ | string | Yes | No | Device name. For a Bluetooth device, you must request the ohos.permission.USE_BLUETOOTH permission. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| address9+ | string | Yes | No | Static MAC address of the device. For a Bluetooth device, you must request the ohos.permission.USE_BLUETOOTH permission. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| sampleRates9+ | Array<number> | Yes | No | Supported sampling rates. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| channelCounts9+ | Array<number> | Yes | No | Number of channels supported. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| channelMasks9+ | Array<number> | Yes | No | Supported channel masks. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| displayName10+ | string | Yes | No | Display name of the device. **System capability**: SystemCapability.Multimedia.Audio.Device **Atomic service API**: This API can be used in atomic services since API version 12. |
| encodingTypes11+ | Array<[AudioEncodingType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioencodingtype8)> | Yes | Yes | Supported encoding types. **System capability**: SystemCapability.Multimedia.Audio.Core **Atomic service API**: This API can be used in atomic services since API version 12. |
| spatializationSupported18+ | boolean | Yes | Yes | Whether the device supports spatial audio rendering. **true** if supported, **false** otherwise. **System capability**: SystemCapability.Multimedia.Audio.Spatialization |
| model22+ | string | Yes | Yes | Model of the device. **System capability**: SystemCapability.Multimedia.Audio.Device |
| capabilities22+ | Array<[AudioStreamInfo](#audiostreaminfo8)> | Yes | Yes | Audio stream capabilities supported by the device. **System capability**: SystemCapability.Multimedia.Audio.Device |

#### AudioDevicePair

Describes the audio device pair used for loopback, including the input device and output device.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| inputDevice | [AudioDeviceDescriptor](#audiodevicedescriptor) | No | No | Input audio device description. |
| outputDevice | [AudioDeviceDescriptor](#audiodevicedescriptor) | No | No | Output audio device description. |

#### VolumeEvent9+

Describes the event received by the application when the volume is changed.

**System capability**: SystemCapability.Multimedia.Audio.Volume

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| volumeType | [AudioVolumeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiovolumetype) | No | No | Audio volume type. |
| volume | number | No | No | Volume to set. The value range can be obtained by calling **getMinVolume** and **getMaxVolume**. |
| updateUi | boolean | No | No | Indicates whether to display the system volume bar. The value **true** indicates yes, and the value **false** indicates no. If your application has a custom volume bar, you are advised to control its display dynamically based on this parameter: if **updateUi** is set to **true**, hide the custom volume bar; if **updateUi** is set to **false**, show it. This helps avoid the issue of both the system volume bar and the custom volume bar being displayed or hidden at the same time. |
| volumeMode19+ | [AudioVolumeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiovolumemode19) | No | Yes | Audio volume mode. The default value is **SYSTEM_GLOBAL**. |

#### MicStateChangeEvent9+

Describes the event received by the application when the microphone mute status is changed.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| mute | boolean | No | No | Mute status of the microphone **true** if muted, **false** otherwise. |

#### StreamVolumeEvent20+

Describes the event received by the application when the audio stream volume is changed.

**System capability**: SystemCapability.Multimedia.Audio.Volume

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | No | No | Audio stream for which the volume changes. |
| volume | number | No | No | Volume. |
| updateUi | boolean | No | No | Indicates whether to display the system volume bar. The value **true** indicates yes, and the value **false** indicates no. If your application has a custom volume bar, you are advised to control its display dynamically based on this parameter: if **updateUi** is set to **true**, hide the custom volume bar; if **updateUi** is set to **false**, show it. This helps avoid the issue of both the system volume bar and the custom volume bar being displayed or hidden at the same time. |
| previousVolume23+ | number | No | Yes | Volume level before change. |

#### DeviceChangeAction

Describes the device connection status and device information.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [DeviceChangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#devicechangetype) | No | No | Device connection status. |
| deviceDescriptors | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | No | Device information. |

#### AudioStreamDeviceChangeInfo11+

Describes the event received by the application when the audio stream device is changed.

**System capability**: SystemCapability.Multimedia.Audio.Device

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| devices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | No | Device information. **Atomic service API**: This API can be used in atomic services since API version 12. |
| changeReason | [AudioStreamDeviceChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiostreamdevicechangereason11) | No | No | Reason for the change. **Atomic service API**: This API can be used in atomic services since API version 12. |
| preDevices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | Yes | Device information before the audio stream device change. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### CurrentOutputDeviceChangedEvent20+

Describes the event indicating that the output device changes.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| devices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | No | Device information. |
| changeReason | [AudioStreamDeviceChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiostreamdevicechangereason11) | No | No | Reason for the device change. |
| recommendedAction | [OutputDeviceChangeRecommendedAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#outputdevicechangerecommendedaction20) | No | No | Recommended action after the device change. |
| preDevices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | Yes | Device information before the output device change. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. |

#### CurrentInputDeviceChangedEvent21+

Describes the event indicating that the input device changes.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| devices | [AudioDeviceDescriptors](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-t#audiodevicedescriptors) | No | No | Device information. |
| changeReason | [AudioStreamDeviceChangeReason](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audiostreamdevicechangereason11) | No | No | Reason for the device change. |

#### AudioTimestampInfo19+

Describes the information about the audio stream timestamp and the current data frame position.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| framePos | number | Yes | No | Position of the current data frame for playback or recording. |
| timestamp | number | Yes | No | Timestamp corresponding to the current data frame position during playback or recording, in nanoseconds. |

#### AudioCapturerInfo8+

Describes audio capturer information.

**System capability**: SystemCapability.Multimedia.Audio.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| source | [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8) | No | No | Audio source type. |
| capturerFlags | number | No | No | Flags that control the capturer behavior. Set this parameter to **0**. |

#### AudioCapturerOptions8+

Describes audio capturer configurations.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamInfo | [AudioStreamInfo](#audiostreaminfo8) | No | No | Audio stream information. **System capability**: SystemCapability.Multimedia.Audio.Capturer |
| capturerInfo | [AudioCapturerInfo](#audiocapturerinfo8) | No | No | Audio capturer information. **System capability**: SystemCapability.Multimedia.Audio.Capturer |
| playbackCaptureConfig(deprecated) | [AudioPlaybackCaptureConfig](#audioplaybackcaptureconfigdeprecated) | No | Yes | Configuration for capturing played audio. **System capability**: SystemCapability.Multimedia.Audio.PlaybackCapture This API is supported since API version 10 and deprecated since API version 12. You are advised to use [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture) instead. |
| playbackCaptureMode | [AudioPlaybackCaptureMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#audioplaybackcapturemode) | No | Yes | Internal recording mode. It can be set to an enumeration value from **AudioPlaybackCaptureMode** or a bitwise OR combination of the enumeration values. Currently, only **MODE_DEFAULT** (0x0), **MODE_MEDIA** (0x1), **MODE_EXCLUDING_SELF** (0x8000), and the bitwise OR combination of **MODE_MEDIA** and **MODE_EXCLUDING_SELF** (0x8001) are supported. **Since:** 26.0.0 **Model restriction:** This API can be used only in the stage model. **System capability**: SystemCapability.Multimedia.Audio.PlaybackCapture |

#### AudioInterrupt(deprecated)

Describes input parameters of audio interruption events.

This API is supported since API version 7 and deprecated since API version 9.

When requesting audio focus, you are advised to use [AudioRendererOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendereroptions8).rendererInfo instead. [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) determines the focus policy of the audio stream.

You are advised to use [on('audioInterrupt')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onaudiointerrupt9) to listen for the audio focus event [InterruptEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#interruptevent9) instead of the audio interruption event.

Using the deprecated API [on('interrupt')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiomanager#oninterruptdeprecated) will not interrupt the audio stream of the new mechanism, and no focus interruption event will be received.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| streamUsage | [StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) | No | No | Audio stream usage. **Note:** This feature is supported since API version 7 and deprecated since API version 9. You are advised to use [AudioRendererOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendereroptions8).rendererInfo instead. |
| contentType | [ContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#contenttypedeprecated) | No | No | Audio content type. **Note:** This feature is supported since API version 7 and deprecated since API version 9. You are advised to use [AudioRendererOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#audiorendereroptions8).rendererInfo instead. |
| pauseWhenDucked | boolean | No | No | Whether audio playback can be paused during an audio interruption. **true** if audio playback can be paused, and **false** otherwise. **Note:** This feature is supported since API version 7 and deprecated since API version 9. You are advised to use [InterruptEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-i#interruptevent9).hintType instead. |

#### CaptureFilterOptions(deprecated)

Defines the options for filtering the played audio streams to be recorded.

This API is supported since API version 10 and deprecated since API version 12. You are advised to use [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture) instead.

**System capability**: SystemCapability.Multimedia.Audio.PlaybackCapture

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| usages | Array<[StreamUsage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage)> | No | No | **StreamUsage** of the audio stream to be recorded. You can specify zero or more stream usages. If the array is empty, the audio stream for which **StreamUsage** is **STREAM_USAGE_MUSIC**, **STREAM_USAGE_MOVIE**, **STREAM_USAGE_GAME**, or **STREAM_USAGE_AUDIOBOOK** is recorded by default. In API version 10, **CaptureFilterOptions** supports **StreamUsage.STREAM_USAGE_VOICE_COMMUNICATION**, and therefore the ohos.permission.CAPTURE_VOICE_DOWNLINK_AUDIO permission is required. Only system applications can request this permission. Since API version 11, **CaptureFilterOptions** does not support **StreamUsage.STREAM_USAGE_VOICE_COMMUNICATION**. Therefore, no permission is required for calling this API. |

#### AudioPlaybackCaptureConfig(deprecated)

Defines configuration for capturing played audio.

This API is supported since API version 10 and deprecated since API version 12. You are advised to use [AVScreenCapture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avscreencapture) instead.

**System capability**: SystemCapability.Multimedia.Audio.PlaybackCapture

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| filterOptions | [CaptureFilterOptions](#capturefilteroptionsdeprecated) | No | No | Options for filtering the played audio streams to be recorded. |

#### InterruptAction(deprecated)

Describes the callback invoked for audio interruption or focus gain events.

This API is supported since API version 7 and deprecated since API version 9. You are advised to use [InterruptEvent](#interruptevent9) instead.

**System capability**: SystemCapability.Multimedia.Audio.Renderer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| actionType | [InterruptActionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interruptactiontypedeprecated) | No | No | Returned event type. The value **TYPE_ACTIVATED** means the focus gain event, and **TYPE_INTERRUPT** means the audio interruption event. |
| type | [InterruptType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interrupttype) | No | Yes | Type of the audio interruption event. |
| hint | [InterruptHint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#interrupthint) | No | Yes | Hint provided along with the audio interruption event. |
| activated | boolean | No | Yes | Whether the focus is gained or released. **true** if the focus is gained or released, **false** if the focus fails to be gained or released. |

#### SystemRecordControllerConfig

Describes the configuration information of the system recording control panel.

**Since:** 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Multimedia.Audio.Capturer

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sourceType | [SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#sourcetype8) | No | No | Audio source type expected to be used by the application. The system determines the recording scenario based on this parameter and provides users with matched noise reduction mode options. The supported audio source types include **SOURCE_TYPE_MIC**, **SOURCE_TYPE_CAMCORDER**, and **SOURCE_TYPE_LIVE**. |
