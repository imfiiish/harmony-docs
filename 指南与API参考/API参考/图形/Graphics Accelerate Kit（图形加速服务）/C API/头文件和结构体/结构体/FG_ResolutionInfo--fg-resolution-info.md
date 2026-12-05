---
title: "FG_ResolutionInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-resolution-info
fileName: fg-resolution-info
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# FG_ResolutionInfo

#### 概述

此结构体描述超帧输入输出图像的分辨率。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [frame_generation_base.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/frame-generation-base-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FG_Dimension2D](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-dimension2-d) [inputColorResolution](#inputcolorresolution) | 真实渲染帧颜色缓冲区分辨率。 |
| [FG_Dimension2D](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-dimension2-d) [inputDepthStencilResolution](#inputdepthstencilresolution) | 真实渲染帧深度模板缓冲区分辨率。当设置成0时，系统中会默认使用[inputColorResolution](#inputcolorresolution)作为真实帧深度模板缓冲区分辨率。 |
| [FG_Dimension2D](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-dimension2-d) [outputColorResolution](#outputcolorresolution) | 预测帧缓冲区分辨率。当设置成0时，系统中会默认使用[inputColorResolution](#inputcolorresolution)作为预测帧缓冲区分辨率。 |

#### 结构体成员变量说明

#### inputColorResolution

```
FG_Dimension2D FG_ResolutionInfo::inputColorResolution
```

**描述**

真实渲染帧颜色缓冲区分辨率。

#### inputDepthStencilResolution

```
FG_Dimension2D FG_ResolutionInfo::inputDepthStencilResolution
```

**描述**

真实渲染帧深度模板缓冲区分辨率。当设置成0时，系统中会默认使用[inputColorResolution](#inputcolorresolution)作为真实帧深度模板缓冲区分辨率。

#### outputColorResolution

```
FG_Dimension2D FG_ResolutionInfo::outputColorResolution
```

**描述**

预测帧缓冲区分辨率。当设置成0时，系统中会默认使用[inputColorResolution](#inputcolorresolution)作为预测帧缓冲区分辨率。
