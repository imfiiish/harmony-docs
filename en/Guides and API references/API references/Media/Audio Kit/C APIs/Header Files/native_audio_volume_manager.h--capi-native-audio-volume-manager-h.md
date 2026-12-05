---
title: "native_audio_volume_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h
fileName: capi-native-audio-volume-manager-h
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:11"
---
# native_audio_volume_manager.h

#### Overview

Declares the audio volume manager APIs.

The APIs in this file are used to create an AudioVolumeManager.

**File to include:** <ohaudio/native_audio_volume_manager.h>

**Library**: libohaudio.so

**System capability**: SystemCapability.Multimedia.Audio.Core

**Since**: 20

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) | OH_AudioVolumeManager | Declares an audio volume manager. The audio volume manager provides multiple functions for developers to obtain system volume information. |

#### Function

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_AudioVolumeManager_OnStreamVolumeChangeCallback)(void *userData, OH_AudioStream_Usage usage, int32_t volumeLevel, bool updateUi)](#oh_audiovolumemanager_onstreamvolumechangecallback) | OH_AudioVolumeManager_OnStreamVolumeChangeCallback | Defines the prototype of the volume change callback function, which is used to pass to [OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerstreamvolumechangecallback). |
| [typedef void (*OH_AudioVolumeManager_OnRingerModeChangeCallback)(void *userData, OH_AudioRingerMode ringerMode)](#oh_audiovolumemanager_onringermodechangecallback) | OH_AudioVolumeManager_OnRingerModeChangeCallback | Defines the prototype of the ring mode change callback function, which is used to pass to [OH_AudioVolumeManager_RegisterRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerringermodechangecallback). |
| [OH_AudioCommon_Result OH_AudioManager_GetAudioVolumeManager(OH_AudioVolumeManager **volumeManager)](#oh_audiomanager_getaudiovolumemanager) | - | Obtains the volume manager instance. To use the volume manager related functions, you must first obtain the volume manager instance. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_GetMaxVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *maxVolumeLevel)](#oh_audiovolumemanager_getmaxvolumebyusage) | - | Obtains the maximum volume level of the audio stream of the specified usage type. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_GetMinVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *minVolumeLevel)](#oh_audiovolumemanager_getminvolumebyusage) | - | Obtains the minimum volume level of the audio stream of the specified usage type. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_GetVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *volumeLevel)](#oh_audiovolumemanager_getvolumebyusage) | - | Obtains the system volume level of the audio stream of the specified usage type. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_IsMuteByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, bool *muted)](#oh_audiovolumemanager_ismutebyusage) | - | Checks whether the audio stream of the specified usage type is muted. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, OH_AudioVolumeManager_OnStreamVolumeChangeCallback callback, void *userData)](#oh_audiovolumemanager_registerstreamvolumechangecallback) | - | Registers the callback function for audio stream volume changes. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_UnregisterStreamVolumeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnStreamVolumeChangeCallback callback)](#oh_audiovolumemanager_unregisterstreamvolumechangecallback) | - | Unregisters the callback function for audio stream volume changes. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_GetRingerMode(OH_AudioVolumeManager *volumeManager, OH_AudioRingerMode *ringerMode)](#oh_audiovolumemanager_getringermode) | - | Obtains the current ring mode. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_RegisterRingerModeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnRingerModeChangeCallback callback, void *userData)](#oh_audiovolumemanager_registerringermodechangecallback) | - | Registers the callback function for ring mode changes. |
| [OH_AudioCommon_Result OH_AudioVolumeManager_UnregisterRingerModeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnRingerModeChangeCallback callback)](#oh_audiovolumemanager_unregisterringermodechangecallback) | - | Unregisters the callback function for ring mode changes. |

#### Function Description

#### OH_AudioVolumeManager_OnStreamVolumeChangeCallback()

```
typedef void (*OH_AudioVolumeManager_OnStreamVolumeChangeCallback)(void *userData, OH_AudioStream_Usage usage, int32_t volumeLevel, bool updateUi)
```

**Description**

Defines the prototype of the volume change callback function, which is used to pass to [OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerstreamvolumechangecallback).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| void *userData | Pointer to the user-defined data. |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Usage type of the stream whose volume is adjusted. |
| int32_t volumeLevel | Volume after the change. |
| bool updateUi | Whether to display the volume change on the UI. The value **true** means to display, and **false** means not to display. |

#### OH_AudioVolumeManager_OnRingerModeChangeCallback()

```
typedef void (*OH_AudioVolumeManager_OnRingerModeChangeCallback)(void *userData, OH_AudioRingerMode ringerMode)
```

**Description**

Defines the prototype of the ring mode change callback function, which is used to pass to [OH_AudioVolumeManager_RegisterRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerringermodechangecallback).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| void *userData | Pointer to the user-defined data. |
| [OH_AudioRingerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audioringermode) ringerMode | Ring mode after the switch. |

#### OH_AudioManager_GetAudioVolumeManager()

```
OH_AudioCommon_Result OH_AudioManager_GetAudioVolumeManager(OH_AudioVolumeManager **volumeManager)
```

**Description**

Obtains the volume manager instance.

To use the volume manager related functions, you must first obtain the volume manager instance.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) **volumeManager | Pointer to the address of an OH_AudioVolumeManager pointer, used to receive the obtained volume manager instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. AUDIOCOMMON_RESULT_SUCCESS: function execution succeeded. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: the parameter volumeManager is nullptr. |

#### OH_AudioVolumeManager_GetMaxVolumeByUsage()

```
OH_AudioCommon_Result OH_AudioVolumeManager_GetMaxVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *maxVolumeLevel)
```

**Description**

Obtains the maximum volume level of the audio stream of the specified usage type.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage type used to map a specific volume type. |
| int32_t *maxVolumeLevel | Used to receive the maximum volume returned. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | AUDIOCOMMON_RESULT_SUCCESS: function execution succeeded. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: the parameter volumeManager or maxVolumeLevel is nullptr, or usage is an invalid value. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system processing error. |

#### OH_AudioVolumeManager_GetMinVolumeByUsage()

```
OH_AudioCommon_Result OH_AudioVolumeManager_GetMinVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *minVolumeLevel)
```

**Description**

Obtains the minimum volume level of the audio stream of the specified usage type.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage type used to map a specific volume type. |
| int32_t *minVolumeLevel | Pointer to the variable used to receive the minimum volume returned. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. Returns AUDIOCOMMON_RESULT_SUCCESS if the function execution is successful. Returns AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM if volumeManager or minVolumeLevel is nullptr, or usage is an invalid value. Returns AUDIOCOMMON_RESULT_ERROR_SYSTEM if a system processing error occurs. |

#### OH_AudioVolumeManager_GetVolumeByUsage()

```
OH_AudioCommon_Result OH_AudioVolumeManager_GetVolumeByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, int32_t *volumeLevel)
```

**Description**

Obtains the system volume level of the audio stream of the specified usage type.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage type used to map a specific volume type. |
| int32_t *volumeLevel | Used to receive the returned system volume. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. Returns AUDIOCOMMON_RESULT_SUCCESS if the function execution is successful. Returns AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM if volumeManager or volumeLevel is nullptr, or usage is an invalid value. Returns AUDIOCOMMON_RESULT_ERROR_SYSTEM if a system processing error occurs. |

#### OH_AudioVolumeManager_IsMuteByUsage()

```
OH_AudioCommon_Result OH_AudioVolumeManager_IsMuteByUsage(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, bool *muted)
```

**Description**

Checks whether the audio stream of the specified usage type is muted.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage type used to map a specific volume type. |
| bool *muted | Pointer to the parameter used to receive whether the audio stream is muted. The value **true** indicates muted, and **false** indicates not muted. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | AUDIOCOMMON_RESULT_SUCCESS: function execution succeeded. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: the parameter volumeManager or muted is nullptr, or usage is an invalid value. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system processing error. |

#### OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback()

```
OH_AudioCommon_Result OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioStream_Usage usage, OH_AudioVolumeManager_OnStreamVolumeChangeCallback callback, void *userData)
```

**Description**

Registers the callback function for audio stream volume changes.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioStream_Usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiostream-base-h#oh_audiostream_usage) usage | Audio stream usage type used to map a specific volume type to be listened to. |
| [OH_AudioVolumeManager_OnStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onstreamvolumechangecallback) callback | Callback function [OH_AudioVolumeManager_OnStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onstreamvolumechangecallback) invoked when the volume of the listened audio stream changes. |
| void *userData | Pointer to the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. AUDIOCOMMON_RESULT_SUCCESS: function execution succeeded. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: volumeManager, usage, or callback is nullptr, or usage is an invalid value. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system processing error. |

#### OH_AudioVolumeManager_UnregisterStreamVolumeChangeCallback()

```
OH_AudioCommon_Result OH_AudioVolumeManager_UnregisterStreamVolumeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnStreamVolumeChangeCallback callback)
```

**Description**

Unregisters the callback function for audio stream volume changes.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioVolumeManager_OnStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onstreamvolumechangecallback) callback | Callback for the audio stream volume change event, passed in [OH_AudioVolumeManager_RegisterStreamVolumeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerstreamvolumechangecallback), used to unregister. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. Returns AUDIOCOMMON_RESULT_SUCCESS if the function execution is successful. Returns AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM if volumeManager or callback is nullptr. Returns AUDIOCOMMON_RESULT_ERROR_SYSTEM if a system processing error occurs. |

#### OH_AudioVolumeManager_GetRingerMode()

```
OH_AudioCommon_Result OH_AudioVolumeManager_GetRingerMode(OH_AudioVolumeManager *volumeManager, OH_AudioRingerMode *ringerMode)
```

**Description**

Obtains the current ring mode.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioRingerMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audioringermode) *ringerMode | Used to receive the returned ring mode. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. AUDIOCOMMON_RESULT_SUCCESS: function execution succeeded. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: the parameter volumeManager or ringerMode is nullptr. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system processing error. |

#### OH_AudioVolumeManager_RegisterRingerModeChangeCallback()

```
OH_AudioCommon_Result OH_AudioVolumeManager_RegisterRingerModeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnRingerModeChangeCallback callback, void *userData)
```

**Description**

Registers the callback function for ring mode changes.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioVolumeManager_OnRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onringermodechangecallback) callback | Callback invoked when the monitored ring mode changes. This callback is [OH_AudioVolumeManager_OnRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onringermodechangecallback). |
| void *userData | Pointer to the user-defined data. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. Returns AUDIOCOMMON_RESULT_SUCCESS if the function execution is successful. Returns AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM if volumeManager or callback is nullptr. Returns AUDIOCOMMON_RESULT_ERROR_SYSTEM if a system processing error occurs. |

#### OH_AudioVolumeManager_UnregisterRingerModeChangeCallback()

```
OH_AudioCommon_Result OH_AudioVolumeManager_UnregisterRingerModeChangeCallback(OH_AudioVolumeManager *volumeManager, OH_AudioVolumeManager_OnRingerModeChangeCallback callback)
```

**Description**

Unregisters the callback function for ring mode changes.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioVolumeManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiovolumemanager) *volumeManager | Pointer to the volume manager instance obtained through [OH_AudioManager_GetAudioVolumeManager()](#oh_audiomanager_getaudiovolumemanager). |
| [OH_AudioVolumeManager_OnRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_onringermodechangecallback) callback | Callback for the ring mode change event, which is passed in [OH_AudioVolumeManager_RegisterRingerModeChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-volume-manager-h#oh_audiovolumemanager_registerringermodechangecallback) and is to be unregistered. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | Result code. Returns AUDIOCOMMON_RESULT_SUCCESS if the function execution is successful. Returns AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM if volumeManager or callback is nullptr. Returns AUDIOCOMMON_RESULT_ERROR_SYSTEM if a system processing error occurs. |
