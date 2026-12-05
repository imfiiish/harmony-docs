---
title: "native_avplaybackstate.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avplaybackstate-h
fileName: capi-native-avplaybackstate-h
lang: en
section: "Guides and API references > API references > Media > AVSession Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:05"
---
# native_avplaybackstate.h

#### Overview

Defines the playback state.

**File to include:** <multimedia/av_session/native_avplaybackstate.h>

**Library:** libohavsession.so

**System capability:** SystemCapability.Multimedia.AVSession.Core

**Since:** 23

**Related module:** [OHAVSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [AVSession_PlaybackPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-playbackposition) | AVSession_PlaybackPosition | Defines the playback position. |
| [OH_AVSession_AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avplaybackstate) | OH_AVSession_AVPlaybackState | Defines the playback state object. |

#### Functions

| Name | Description |
| --- | --- |
| [AVSession_ErrCode OH_AVSession_GetPlaybackState(OH_AVSession_AVPlaybackState* playbackState, AVSession_PlaybackState* state)](#oh_avsession_getplaybackstate) | Obtains the playback state. |
| [AVSession_ErrCode OH_AVSession_GetPlaybackPosition(OH_AVSession_AVPlaybackState* playbackState, AVSession_PlaybackPosition* position)](#oh_avsession_getplaybackposition) | Obtains the playback position. |
| [AVSession_ErrCode OH_AVSession_GetPlaybackSpeed(OH_AVSession_AVPlaybackState* playbackState, int32_t* speed)](#oh_avsession_getplaybackspeed) | Obtains the playback speed. |
| [AVSession_ErrCode OH_AVSession_GetPlaybackVolume(OH_AVSession_AVPlaybackState* playbackState, int32_t* volume)](#oh_avsession_getplaybackvolume) | Obtains the playback volume. |

#### Function Description

#### OH_AVSession_GetPlaybackState()

```
AVSession_ErrCode OH_AVSession_GetPlaybackState(OH_AVSession_AVPlaybackState* playbackState, AVSession_PlaybackState* state)
```

**Description**

Obtains the playback state.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVSession_AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avplaybackstate)* playbackState | Pointer to the playback state instance object. |
| [AVSession_PlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-base-h#avsession_playbackstate)* state | Pointer to the playback state. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: The parameter verification fails. The possible causes are as follows: 1. The **playbackState** parameter is **nullptr**. 2. The **state** parameter is **nullptr**. |

#### OH_AVSession_GetPlaybackPosition()

```
AVSession_ErrCode OH_AVSession_GetPlaybackPosition(OH_AVSession_AVPlaybackState* playbackState, AVSession_PlaybackPosition* position)
```

**Description**

Obtains the playback position.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVSession_AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avplaybackstate)* playbackState | Pointer to the playback state instance object. |
| [AVSession_PlaybackPosition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-avsession-playbackposition)* position | Pointer to the playback position. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: The parameter verification fails. The possible causes are as follows: 1. The **playbackState** parameter is **nullptr**. 2. The **position** parameter is **nullptr**. |

#### OH_AVSession_GetPlaybackSpeed()

```
AVSession_ErrCode OH_AVSession_GetPlaybackSpeed(OH_AVSession_AVPlaybackState* playbackState, int32_t* speed)
```

**Description**

Obtains the playback speed.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVSession_AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avplaybackstate)* playbackState | Pointer to the playback state instance object. |
| int32_t* speed | Pointer to the playback speed. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: The parameter verification fails. The possible causes are as follows: 1. The **playbackState** parameter is **nullptr**. 2. The **speed** parameter is **nullptr**. |

#### OH_AVSession_GetPlaybackVolume()

```
AVSession_ErrCode OH_AVSession_GetPlaybackVolume(OH_AVSession_AVPlaybackState* playbackState, int32_t* volume)
```

**Description**

Obtains the playback volume.

**Since:** 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVSession_AVPlaybackState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohavsession-oh-avsession-avplaybackstate)* playbackState | Pointer to the playback state instance object. |
| int32_t* volume | Pointer to the playback volume. |

**Return value**

| Type | Description |
| --- | --- |
| [AVSession_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avsession-errors-h#avsession_errcode) | **AV_SESSION_ERR_SUCCESS**: The function is executed successfully. **AV_SESSION_ERR_INVALID_PARAMETER**: The parameter verification fails. The possible causes are as follows: 1. The **playbackState** parameter is **nullptr**. 2. The **volume** parameter is **nullptr**. |
