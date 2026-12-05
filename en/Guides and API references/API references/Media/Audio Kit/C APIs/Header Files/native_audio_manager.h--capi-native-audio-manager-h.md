---
title: "native_audio_manager.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h
fileName: capi-native-audio-manager-h
lang: en
section: "Guides and API references > API references > Media > Audio Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:00"
---
# native_audio_manager.h

#### Overview

The file declares the functions related to an audio manager.

**File to include**: <ohaudio/native_audio_manager.h>

**Library**: libohaudio.so

**System capability**: SystemCapability.Multimedia.Audio.Core

**Since**: 12

**Related module**: [OHAudio](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiomanager) | OH_AudioManager | Describes an audio manager, which is used for audio management. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_AudioManager_OnAudioSceneChangeCallback)(void *userData, OH_AudioScene scene)](#oh_audiomanager_onaudioscenechangecallback) | OH_AudioManager_OnAudioSceneChangeCallback | Defines the prototype of the audio scene change callback function, which is passed in [OH_AudioManager_RegisterAudioSceneChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_audiomanager_registeraudioscenechangecallback). |
| [OH_AudioCommon_Result OH_GetAudioManager(OH_AudioManager **audioManager)](#oh_getaudiomanager) | - | Obtains the audio manager instance. To use audio manager related functions, you must first obtain the audio manager instance. |
| [OH_AudioCommon_Result OH_GetAudioScene(OH_AudioManager* manager, OH_AudioScene *scene)](#oh_getaudioscene) | - | Obtains the audio scene. |
| [OH_AudioCommon_Result OH_AudioManager_RegisterAudioSceneChangeCallback(OH_AudioManager *manager, OH_AudioManager_OnAudioSceneChangeCallback callback, void *userData)](#oh_audiomanager_registeraudioscenechangecallback) | - | Registers the audio scene change callback function. |
| [OH_AudioCommon_Result OH_AudioManager_UnregisterAudioSceneChangeCallback(OH_AudioManager *manager, OH_AudioManager_OnAudioSceneChangeCallback callback)](#oh_audiomanager_unregisteraudioscenechangecallback) | - | Unregisters the audio scene change callback function. |

#### Function Description

#### OH_AudioManager_OnAudioSceneChangeCallback()

```
typedef void (*OH_AudioManager_OnAudioSceneChangeCallback) (void *userData, OH_AudioScene scene)
```

**Description**

Defines the prototype of the audio scene change callback function, which is passed in [OH_AudioManager_RegisterAudioSceneChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_audiomanager_registeraudioscenechangecallback).

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| void *userData | Pointer to user data. |
| [OH_AudioScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audioscene) scene | Audio scene after change. |

#### OH_GetAudioManager()

```
OH_AudioCommon_Result OH_GetAudioManager(OH_AudioManager **audioManager)
```

**Description**

Obtains the audio manager instance.

To use audio manager related functions, you must first obtain the audio manager instance.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiomanager) **audioManager | Address of the pointer to OH_AudioManager, used to receive the obtained audio manager instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | **AUDIOCOMMON_RESULT_SUCCESS**: The function is executed successfully. **AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM**: The **audioManager** parameter is nullptr. |

#### OH_GetAudioScene()

```
OH_AudioCommon_Result OH_GetAudioScene(OH_AudioManager* manager, OH_AudioScene *scene)
```

**Description**

Obtains the audio scene.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiomanager)* manager | Pointer to the audio manager instance obtained through [OH_GetAudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_getaudiomanager). |
| [OH_AudioScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audioscene) *scene | Pointer to an [OH_AudioScene](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audioscene), which is used to receive the audio scene. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | AUDIOCOMMON_RESULT_SUCCESS: The function execution is successful. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: 1. The parameter manager is nullptr; 2. The parameter scene is nullptr. |

#### OH_AudioManager_RegisterAudioSceneChangeCallback()

```
OH_AudioCommon_Result OH_AudioManager_RegisterAudioSceneChangeCallback(OH_AudioManager *manager,OH_AudioManager_OnAudioSceneChangeCallback callback, void *userData)
```

**Description**

Registers the audio scene change callback function.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiomanager) *manager | Pointer to the audio manager instance obtained through [OH_GetAudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_getaudiomanager). |
| [OH_AudioManager_OnAudioSceneChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_audiomanager_onaudioscenechangecallback) callback | Callback invoked when the audio scene changes. |
| void *userData | Pointer to user data. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | AUDIOCOMMON_RESULT_SUCCESS: function execution succeeds. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: 1. The manager parameter is nullptr; 2. The callback parameter is nullptr. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system error. |

#### OH_AudioManager_UnregisterAudioSceneChangeCallback()

```
OH_AudioCommon_Result OH_AudioManager_UnregisterAudioSceneChangeCallback(OH_AudioManager *manager,OH_AudioManager_OnAudioSceneChangeCallback callback)
```

**Description**

Unregisters the audio scene change callback function.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohaudio-oh-audiomanager) *manager | Pointer to the audio manager instance obtained through [OH_GetAudioManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_getaudiomanager). |
| [OH_AudioManager_OnAudioSceneChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_audiomanager_onaudioscenechangecallback) callback | Pointer to the callback function passed in [OH_AudioManager_RegisterAudioSceneChangeCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-manager-h#oh_audiomanager_registeraudioscenechangecallback), used for unregistration. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AudioCommon_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audio-common-h#oh_audiocommon_result) | AUDIOCOMMON_RESULT_SUCCESS: function execution succeeds. AUDIOCOMMON_RESULT_ERROR_INVALID_PARAM: 1. The manager parameter is nullptr; 2. The callback parameter is nullptr. AUDIOCOMMON_RESULT_ERROR_SYSTEM: system error. |
