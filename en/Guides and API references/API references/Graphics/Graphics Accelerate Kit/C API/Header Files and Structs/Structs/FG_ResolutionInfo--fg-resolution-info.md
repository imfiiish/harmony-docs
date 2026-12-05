---
title: "FG_ResolutionInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-resolution-info
fileName: fg-resolution-info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_ResolutionInfo

#### Overview

Describes the resolutions of input and output images for frame generation.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dimension2-d) [inputColorResolution](#inputcolorresolution) | Resolution of the color buffer of real frames. |
| [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dimension2-d) [inputDepthStencilResolution](#inputdepthstencilresolution) | Resolution of the depth stencil buffer of real frames. When this variable is set to **0**, the system will use the value of [inputColorResolution](#inputcolorresolution) as the resolution of the depth stencil buffer of real frames. |
| [FG_Dimension2D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dimension2-d) [outputColorResolution](#outputcolorresolution) | Resolution of the predicted frame buffer. When this variable is set to **0**, the system will use the value of [inputColorResolution](#inputcolorresolution) as the resolution of the predicted frame buffer. |

#### Struct Member Variable Description

#### inputColorResolution

```
FG_Dimension2D FG_ResolutionInfo::inputColorResolution
```

**Description**

Resolution of the color buffer of real frames.

#### inputDepthStencilResolution

```
FG_Dimension2D FG_ResolutionInfo::inputDepthStencilResolution
```

**Description**

Resolution of the depth stencil buffer of real frames. When this variable is set to **0**, the system will use the value of [inputColorResolution](#inputcolorresolution) as the resolution of the depth stencil buffer of real frames.

#### outputColorResolution

```
FG_Dimension2D FG_ResolutionInfo::outputColorResolution
```

**Description**

Resolution of the predicted frame buffer. When this variable is set to **0**, the system will use the value of [inputColorResolution](#inputcolorresolution) as the resolution of the predicted frame buffer.
