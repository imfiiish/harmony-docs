---
title: "FG_IntegrationInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-integration-info
fileName: fg-integration-info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_IntegrationInfo

#### Overview

Describes the integration information about frame generation, including the display mode, whether to separately buffer depth and color textures, and whether to flip the color texture. It takes effect only when [FG_PredictionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode-1) is set to **FG_PREDICTION_MODE_INTERPOLATION**.

**Since:** 5.1.0(18)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_PresentMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_presentmode) [presentMode](#presentmode) | Display mode of predicted frames. |
| bool [textureCachedByGame](#texturecachedbygame) | Indicates whether the game separately buffers the depth texture and color texture for frame generation. If the textures are already buffered, the algorithm will use them directly, without creating additional copies. **false** (default): The algorithm buffers and manages the textures by itself. **true**: The algorithm directly utilizes the game's existing buffers without extra caching. |
| bool [needFlipInputColor](#needflipinputcolor) | Indicates whether the input color texture needs to be flipped. If flipping is required, the algorithm maps the Y-axis coordinates to read the color texture. **false** (default): No flipping is required. **true**: Flipping is required. |
| bool [needFlipOutputColor](#needflipoutputcolor) | Indicates whether a predicted frame needs to be flipped. If flipping is required, the algorithm maps the Y-axis coordinates to produce a flipped output. **false** (default): No flipping is required. **true**: Flipping is required. |

#### Struct Member Variable Description

#### presentMode

```
FG_PresentMode FG_IntegrationInfo::presentMode
```

**Description**

Display mode of predicted frames.

#### textureCachedByGame

```
bool FG_IntegrationInfo::textureCachedByGame
```

**Description**

Indicates whether the game separately buffers the depth texture and color texture for frame generation. If the textures are already buffered, the algorithm will use them directly, without creating additional copies.

#### needFlipInputColor

```
bool FG_IntegrationInfo::needFlipInputColor
```

**Description**

Indicates whether the input color texture needs to be flipped. If flipping is required, the algorithm maps the Y-axis coordinates to read the color texture.

#### needFlipOutputColor

```
bool FG_IntegrationInfo::needFlipOutputColor
```

**Description**

Indicates whether a predicted frame needs to be flipped. If flipping is required, the algorithm maps the Y-axis coordinates to produce a flipped output.
