---
title: "FG_ImageFormat_VK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-image-format-vk
fileName: fg-image-format-vk
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# FG_ImageFormat_VK

#### 概述

此结构体描述超帧输入输出图像的格式信息，该接口仅适配Vulkan图形API平台。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [frame_generation_vk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/frame-generation-vk-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkFormat [inputColorFormat](#inputcolorformat) | 真实渲染帧颜色缓冲区图像格式。 |
| VkFormat [inputDepthStencilFormat](#inputdepthstencilformat) | 深度模板缓冲区图像格式。 |
| VkFormat [outputColorFormat](#outputcolorformat) | 预测帧缓冲区图像格式。 |

#### 结构体成员变量说明

#### inputColorFormat

```
VkFormat FG_ImageFormat_VK::inputColorFormat
```

**描述**

真实渲染帧颜色缓冲区图像格式。

#### inputDepthStencilFormat

```
VkFormat FG_ImageFormat_VK::inputDepthStencilFormat
```

**描述**

深度模板缓冲区图像格式。

#### outputColorFormat

```
VkFormat FG_ImageFormat_VK::outputColorFormat
```

**描述**

预测帧缓冲区图像格式。
