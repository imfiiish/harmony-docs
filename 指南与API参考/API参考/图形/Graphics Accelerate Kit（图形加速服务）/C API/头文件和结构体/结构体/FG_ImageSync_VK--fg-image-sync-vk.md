---
title: "FG_ImageSync_VK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-image-sync-vk
fileName: fg-image-sync-vk
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# FG_ImageSync_VK

#### 概述

此结构体描述超帧输入输出图像同步状态信息，用于创建超帧图像内存屏障。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [frame_generation_vk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/frame-generation-vk-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkAccessFlagBits [accessMask](#accessmask) | 内存访问类型的位掩码。 |
| VkImageLayout [layout](#layout) | 图像和图像子资源的内存布局。 |
| VkPipelineStageFlagBits [stages](#stages) | 管线阶段的位掩码。 |

#### 结构体成员变量说明

#### accessMask

```
VkAccessFlagBits FG_ImageSync_VK::accessMask
```

**描述**

内存访问类型的位掩码。

#### layout

```
VkImageLayout FG_ImageSync_VK::layout
```

**描述**

图像和图像子资源的内存布局。

#### stages

```
VkPipelineStageFlagBits FG_ImageSync_VK::stages
```

**描述**

管线阶段的位掩码。
