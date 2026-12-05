---
title: "FG_AlgorithmModeInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-algorithm-mode-info
fileName: fg-algorithm-mode-info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_AlgorithmModeInfo

#### Overview

Describes the frame generation algorithm mode information.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_PredictionMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode-1) [predictionMode](#predictionmode) | Frame prediction algorithm mode. The interpolation mode and extrapolation mode are supported. |
| [FG_MeMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_memode-1) [meMode](#memode) | Motion estimation algorithm mode. The basic mode and enhanced mode are supported. |

#### Struct Member Variable Description

#### meMode

```
FG_MeMode FG_AlgorithmModeInfo::meMode
```

**Description**

Motion estimation algorithm mode. The basic mode and enhanced mode are supported.

#### predictionMode

```
FG_PredictionMode FG_AlgorithmModeInfo::predictionMode
```

**Description**

Frame prediction algorithm mode. The interpolation mode and extrapolation mode are supported.
