---
title: "OpenGTX_GameSceneInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___game_scene_info
fileName: _open_g_t_x___game_scene_info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# OpenGTX_GameSceneInfo

#### Overview

Describes the game scene information. This struct is passed by a game app after obtaining the scene information.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [opengtx_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OpenGTX_SceneID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_sceneid-1) [sceneID](#sceneid) | Game scene type. |
| char* [description](#description) | Game scene description. The value is a string of 0 to 256 bytes. |
| int32_t [recommendFPS](#recommendfps) | Recommended frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. |
| int32_t [minFPS](#minfps) | Expected minimum frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. |
| int32_t [maxFPS](#maxfps) | Expected maximum frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. |
| [OpenGTX_ResolutionValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___resolution_value) [resolutionCurValue](#resolutioncurvalue) | Resolution of the current scene. The value ranges from 360p to 8K. |

#### Struct Member Variable Description

#### description

```
char* OpenGTX_GameSceneInfo::description
```

**Description**

Game scene description. The value is a string of 0 to 256 bytes.

#### maxFPS

```
int32_t OpenGTX_GameSceneInfo::maxFPS
```

**Description**

Expected maximum frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned.

#### minFPS

```
int32_t OpenGTX_GameSceneInfo::minFPS
```

**Description**

Expected minimum frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned.

#### recommendFPS

```
int32_t OpenGTX_GameSceneInfo::recommendFPS
```

**Description**

Recommended frame rate for the current scene. The value range is 0 and [30, [targetFPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description#targetfps)]. If this variable is set to **0**, the value does not take effect. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned.

#### resolutionCurValue

```
OpenGTX_ResolutionValue OpenGTX_GameSceneInfo::resolutionCurValue
```

**Description**

Resolution of the current scene. The value ranges from 360p to 8K.

#### sceneID

```
OpenGTX_SceneID OpenGTX_GameSceneInfo::sceneID
```

**Description**

Game scene type.
