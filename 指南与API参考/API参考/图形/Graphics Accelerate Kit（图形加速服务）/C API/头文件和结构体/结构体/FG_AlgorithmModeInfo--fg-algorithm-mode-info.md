---
title: "FG_AlgorithmModeInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-algorithm-mode-info
fileName: fg-algorithm-mode-info
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# FG_AlgorithmModeInfo

#### 概述

此结构体描述超帧算法模式信息。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [frame_generation_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/frame-generation-base-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FG_PredictionMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#fg_predictionmode-1) [predictionMode](#predictionmode) | 超帧预测算法模式，支持内插模式和外插模式。 |
| [FG_MeMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#fg_memode-1) [meMode](#memode) | 超帧运动估计算法模式，支持基础模式和增强模式。 |

#### 结构体成员变量说明

#### meMode

```
FG_MeMode FG_AlgorithmModeInfo::meMode
```

**描述**

超帧运动估计算法模式，支持基础模式和增强模式。

#### predictionMode

```
FG_PredictionMode FG_AlgorithmModeInfo::predictionMode
```

**描述**

超帧预测算法模式，支持内插模式和外插模式。
