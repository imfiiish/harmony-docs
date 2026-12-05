---
title: "native_audio_stream_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h
fileName: capi-native-audio-stream-manager-h
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:05"
---
# native_audio_stream_manager.h

#### Overview

Declares the APIs related to the audio stream manager.

The APIs in this file are used to create an AudioStreamManager and to set and manage audio streams.

**File to include:** <ohaudio/native_audio_stream_manager.h>

**Library**: libohaudio.so

**System capability**: SystemCapability.Multimedia.Audio.Core

**Since**: 19

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) | OH_AudioStreamManager | Declares the audio stream manager, which is used to manage audio stream related functions. |

#### Function

| Name | Description |
| --- | --- |
| [OH_AudioCommon_Result OH_AudioManager_GetAudioStreamManager(OH_AudioStreamManager **streamManager)](#oh_audiomanager_getaudiostreammanager) | Obtains the audio stream manager handle. |
| [OH_AudioCommon_Result OH_AudioStreamManager_GetDirectPlaybackSupport(OH_AudioStreamManager *audioStreamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage, OH_AudioStream_DirectPlaybackMode *directPlaybackMode)](#oh_audiostreammanager_getdirectplaybacksupport) | Obtains the direct playback mode through a route supported by the current audio stream. |
| [OH_AudioCommon_Result OH_AudioStreamManager_IsAcousticEchoCancelerSupported(OH_AudioStreamManager *streamManager, OH_AudioStream_SourceType sourceType, bool *supported)](#oh_audiostreammanager_isacousticechocancelersupported) | Queries whether the specified recording stream type usage scenario supports acoustic echo cancellation. |
| [bool OH_AudioStreamManager_IsFastPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)](#oh_audiostreammanager_isfastplaybacksupported) | Queries whether the current device supports low-latency playback for the specified audio stream information and usage scenario. |
| [bool OH_AudioStreamManager_IsFastRecordingSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_SourceType source)](#oh_audiostreammanager_isfastrecordingsupported) | Queries whether the current device supports low-latency recording for the specified audio stream information and usage scenario. |
| [bool OH_AudioStreamManager_IsIntelligentNoiseReductionEnabledForCurrentDevice(OH_AudioStreamManager *streamManager, OH_AudioStream_SourceType source)](#oh_audiostreammanager_isintelligentnoisereductionenabledforcurrentdevice) | Queries whether intelligent noise reduction is enabled for the specified recording stream type. |
| [bool OH_AudioStreamManager_IsMultichannelPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)](#oh_audiostreammanager_ismultichannelplaybacksupported) | Queries whether the current device supports multichannel playback for the specified audio stream information and usage scenario. |
| [bool OH_AudioStreamManager_IsDirectPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)](#oh_audiostreammanager_isdirectplaybacksupported) | Queries whether the current device supports direct playback for the specified audio stream information and usage scenario. |
| [bool OH_AudioStreamManager_IsOffloadPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)](#oh_audiostreammanager_isoffloadplaybacksupported) | Queries whether the current device supports low-power playback for the specified audio stream information and usage scenario. |

#### Function Description

#### OH_AudioManager_GetAudioStreamManager()

```
OH_AudioCommon_Result OH_AudioManager_GetAudioStreamManager(OH_AudioStreamManager **streamManager)
```

**Description**

Obtains the audio stream manager handle.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) **streamManager | Audio stream manager handle. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. AUDIOCOMMON_RESULT_SUCCESS = 0: the function is executed successfully. AUDIOCOMMON_RESULT_ERROR_SYSTEM = 6800301: system state error. |

#### OH_AudioStreamManager_GetDirectPlaybackSupport()

```
OH_AudioCommon_Result OH_AudioStreamManager_GetDirectPlaybackSupport(OH_AudioStreamManager *audioStreamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage, OH_AudioStream_DirectPlaybackMode *directPlaybackMode)
```

**Description**

Obtains the direct playback mode through a route supported by the current audio stream.

**Since**: 19

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *audioStreamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage scenario. |
| [OH_AudioStream_DirectPlaybackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_directplaybackmode) *directPlaybackMode | Pointer to [OH_AudioStream_DirectPlaybackMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_directplaybackmode), used to obtain the direct playback mode through a route supported by the current audio stream. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. AUDIOCOMMON_RESULT_SUCCESS = 0: the function is executed successfully. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM = 6800101: 1. The parameter audioStreamManager is nullptr; 2. The parameter streamInfo is nullptr; 3. The parameter usage is invalid; 4. The parameter directPlaybackMode is nullptr. |

#### OH_AudioStreamManager_IsAcousticEchoCancelerSupported()

```
OH_AudioCommon_Result OH_AudioStreamManager_IsAcousticEchoCancelerSupported(OH_AudioStreamManager *streamManager, OH_AudioStream_SourceType sourceType, bool *supported)
```

**Description**

Queries whether the specified recording stream type usage scenario supports acoustic echo cancellation.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStream_SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sourcetype) sourceType | Usage scenario of the specified audio input stream. |
| bool *supported | Pointer to the parameter indicating whether the specified source type supports acoustic echo cancellation. The value **true** indicates that acoustic echo cancellation is supported, and **false** indicates that it is not supported. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. **AUDIOCOMMON_RESULT_SUCCESS = 0**: The function is executed successfully. **AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM = 6800101**: 1. The **streamManager** parameter is **nullptr**. 2. The **sourceType** parameter is invalid; 3. The **supported** parameter is **nullptr**. |

#### OH_AudioStreamManager_IsFastPlaybackSupported()

```
bool OH_AudioStreamManager_IsFastPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)
```

**Description**

Queries whether the current device supports low-latency playback for the specified audio stream information and usage scenario.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage scenario. |

**Returns**

| Type | Description |
| --- | --- |
| bool | true if low-latency playback is supported; false otherwise. |

#### OH_AudioStreamManager_IsFastRecordingSupported()

```
bool OH_AudioStreamManager_IsFastRecordingSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_SourceType source)
```

**Description**

Queries whether the current device supports low-latency recording for the specified audio stream information and usage scenario.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer. |
| [OH_AudioStream_SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sourcetype) source | Audio stream usage scenario. |

**Returns**

| Type | Description |
| --- | --- |
| bool | true indicates that low-latency recording is supported, and false indicates the opposite. |

#### OH_AudioStreamManager_IsIntelligentNoiseReductionEnabledForCurrentDevice()

```
bool OH_AudioStreamManager_IsIntelligentNoiseReductionEnabledForCurrentDevice(OH_AudioStreamManager *streamManager, OH_AudioStream_SourceType source)
```

**Description**

Queries whether intelligent noise reduction is enabled for the specified recording stream type.

**Since:** 21

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStream_SourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_sourcetype) source | Audio stream usage scenario determined based on the audio device and pipeline type selection result. |

**Returns**

| Type | Description |
| --- | --- |
| bool | true indicates that the intelligent noise reduction switch is enabled, and false indicates that the switch is disabled. |

#### OH_AudioStreamManager_IsMultichannelPlaybackSupported()

```
bool OH_AudioStreamManager_IsMultichannelPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)
```

**Description**

Queries whether the current device supports multichannel playback for the specified audio stream information and usage scenario.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer, used to describe the basic audio format. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage scenario, used to determine the selection result of the audio device and route type. |

**Returns**

| Type | Description |
| --- | --- |
| bool | Returns true if multichannel playback is supported, and false otherwise. |

#### OH_AudioStreamManager_IsDirectPlaybackSupported()

```
bool OH_AudioStreamManager_IsDirectPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)
```

**Description**

Queries whether the current device supports direct playback for the specified audio stream information and usage scenario.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer, used to describe the basic audio format. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage scenario, used to determine the selection result of the audio device and route type. |

**Returns**

| Type | Description |
| --- | --- |
| bool | The value**true** indicates that direct playback is supported, and **false** indicates the opposite. |

#### OH_AudioStreamManager_IsOffloadPlaybackSupported()

```
bool OH_AudioStreamManager_IsOffloadPlaybackSupported(OH_AudioStreamManager *streamManager, OH_AudioStreamInfo *streamInfo, OH_AudioStream_Usage usage)
```

**Description**

Queries whether the current device supports low-power playback for the specified audio stream information and usage scenario.

**Since:** 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreammanager) *streamManager | Audio stream manager handle. Obtain the handle through [OH_AudioManager_GetAudioStreamManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-stream-manager-h#oh_audiomanager_getaudiostreammanager). |
| [OH_AudioStreamInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiostreaminfo) *streamInfo | Audio stream information pointer, used to describe the basic audio format. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage scenario, used to determine the selection result of the audio device and route type. |

**Returns**

| Type | Description |
| --- | --- |
| bool | true if low-power playback is supported; false otherwise. |
