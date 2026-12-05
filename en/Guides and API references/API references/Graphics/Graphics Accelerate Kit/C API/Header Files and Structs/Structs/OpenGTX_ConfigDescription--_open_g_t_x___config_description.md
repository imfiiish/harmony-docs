---
title: "OpenGTX_ConfigDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___config_description
fileName: _open_g_t_x___config_description
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# OpenGTX_ConfigDescription

#### Overview

Describes the OpenGTX property settings.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [opengtx_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OpenGTX_LTPO_Mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_ltpo_mode-1) [mode](#mode) | LTPO mode, including the scene mode, touch mode, and adaptive mode. |
| int32_t [targetFPS](#targetfps) | Target frame rate of a game app. The value range is [30, 144]. |
| char* [packageName](#packagename) | Game bundle name. The value is a string of 1 to 256 bytes. |
| char* [appVersion](#appversion) | Game app version. The value is a string of 1 to 256 bytes. |
| [OpenGTX_EngineType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_enginetype-1) [engineType](#enginetype) | Game engine type. |
| char* [engineVersion](#engineversion) | Game engine version. The value is a string of 0 to 256 bytes. |
| [OpenGTX_GameType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_gametype-1) [gameType](#gametype) | Game type. |
| [OpenGTX_PictureQualityMaxLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#opengtx_picturequalitymaxlevel-1) [pictureQualityMaxLevel](#picturequalitymaxlevel) | Image quality. |
| [OpenGTX_ResolutionValue](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___resolution_value) [resolutionMaxValue](#resolutionmaxvalue) | Maximum resolution supported by a game app. The value ranges from 360p to 8K. |
| int32_t [gameMainThreadId](#gamemainthreadid) | ID of a logic thread of a game app. The value range is [0, ∞). |
| int32_t [gameRenderThreadId](#gamerenderthreadid) | ID of a rendering thread of a game app. The value range is [0, ∞). |
| int32_t [gameKeyThreadIds](#gamekeythreadids5) [5] | List of key thread IDs of a game app. The ID value range is [0, ∞). |
| bool [vulkanSupport](#vulkansupport) | Indicates whether Vulkan is supported. The value is **true** or **false**. |

#### Struct Member Variable Description

#### appVersion

```
char* OpenGTX_ConfigDescription::appVersion
```

**Description**

Game app version. The value is a string of 1 to 256 bytes.

#### engineType

```
OpenGTX_EngineType OpenGTX_ConfigDescription::engineType
```

**Description**

Game engine type.

#### engineVersion

```
char* OpenGTX_ConfigDescription::engineVersion
```

**Description**

Game engine version. The value is a string of 0 to 256 bytes.

#### gameKeyThreadIds[5]

```
int32_t OpenGTX_ConfigDescription::gameKeyThreadIds[5]
```

**Description**

List of key thread IDs of a game app. The ID value range is [0, ∞).

#### gameMainThreadId

```
int32_t OpenGTX_ConfigDescription::gameMainThreadId
```

**Description**

ID of a logic thread of a game app. The value range is [0, ∞).

#### gameRenderThreadId

```
int32_t OpenGTX_ConfigDescription::gameRenderThreadId
```

**Description**

ID of a rendering thread of a game app. The value range is [0, ∞).

#### gameType

```
OpenGTX_GameType OpenGTX_ConfigDescription::gameType
```

**Description**

Game type.

#### mode

```
OpenGTX_LTPO_Mode OpenGTX_ConfigDescription::mode
```

**Description**

LTPO mode, including the scene mode, touch mode, and adaptive mode.

#### packageName

```
char* OpenGTX_ConfigDescription::packageName
```

**Description**

Game bundle name. The value is a string of 1 to 256 bytes.

#### pictureQualityMaxLevel

```
OpenGTX_PictureQualityMaxLevel OpenGTX_ConfigDescription::pictureQualityMaxLevel
```

**Description**

Image quality.

#### resolutionMaxValue

```
OpenGTX_ResolutionValue OpenGTX_ConfigDescription::resolutionMaxValue
```

**Description**

Maximum resolution supported by a game app. The value ranges from 360p to 8K.

#### targetFPS

```
int32_t OpenGTX_ConfigDescription::targetFPS
```

**Description**

Target frame rate of a game app. The value range is [30, 144].

#### vulkanSupport

```
bool OpenGTX_ConfigDescription::vulkanSupport
```

**Description**

Indicates whether Vulkan is supported.
