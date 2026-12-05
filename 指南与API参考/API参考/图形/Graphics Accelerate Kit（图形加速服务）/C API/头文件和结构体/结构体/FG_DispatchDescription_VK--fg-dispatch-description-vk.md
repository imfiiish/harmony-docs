---
title: "FG_DispatchDescription_VK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-dispatch-description-vk
fileName: fg-dispatch-description-vk
lang: cn
section: "指南与API参考 > API参考 > 图形 > Graphics Accelerate Kit（图形加速服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# FG_DispatchDescription_VK

#### 概述

此结构体描述下发帧生成命令[HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk)需要的参数信息，每一帧都需要进行更新。该接口仅适配Vulkan图形API平台。

**起始版本：** 5.0.0(12)

**相关模块：** [GraphicsAccelerate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate)

**所在头文件：** [frame_generation_vk.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/frame-generation-vk-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-image-info-vk) [inputColorInfo](#inputcolorinfo) | 真实渲染帧颜色缓冲区图像实例，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。 |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-image-info-vk) [inputDepthStencilInfo](#inputdepthstencilinfo) | 真实渲染帧深度模板缓冲区图像实例，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。 |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-image-info-vk) [outputColorInfo](#outputcolorinfo) | 预测帧缓冲区图像实例 ，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。 |
| [FG_Mat4x4](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-mat4x4) [viewProj](#viewproj) | 真实渲染帧视图投影矩阵，即世界空间到相机裁剪空间坐标系转换矩阵，矩阵必须是4x4列主序的矩阵。 |
| [FG_Mat4x4](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-mat4x4) [invViewProj](#invviewproj) | 真实渲染帧视图投影逆矩阵，即相机裁剪空间到世界空间坐标系转换矩阵，矩阵必须是4x4列主序的矩阵。 |
| VkCommandBuffer [vkCommandBuffer](#vkcommandbuffer) | 用于录入超帧绘制指令的命令缓冲区。 |
| uint8_t [frameIdx](#frameidx) | 当前帧序号，序号计数从0开始。该值必须小于[FG_ContextDescription_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-context-description-vk)中的framesInFlight，否则会返回错误码FG_INVALID_PARAMETER。 |

#### 结构体成员变量说明

#### frameIdx

```
uint8_t FG_DispatchDescription_VK::frameIdx
```

**描述**

当前帧序号，序号计数从0开始。该值必须小于[FG_ContextDescription_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/fg-context-description-vk)中的framesInFlight，否则会返回错误码FG_INVALID_PARAMETER。

#### inputColorInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::inputColorInfo
```

**描述**

真实渲染帧颜色缓冲图像实例，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。

#### inputDepthStencilInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::inputDepthStencilInfo
```

**描述**

真实渲染帧深度模板缓冲区图像实例，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。

#### invViewProj

```
FG_Mat4x4 FG_DispatchDescription_VK::invViewProj
```

**描述**

真实渲染帧视图投影逆矩阵，即相机裁剪空间到世界空间坐标系转换矩阵，矩阵必须是4x4列主序的矩阵。

#### outputColorInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::outputColorInfo
```

**描述**

预测帧缓冲区图像实例，该图像实例由[HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk)创建，由[HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk)销毁。

#### viewProj

```
FG_Mat4x4 FG_DispatchDescription_VK::viewProj
```

**描述**

真实渲染帧视图投影矩阵，即世界空间到相机裁剪空间坐标系转换矩阵，矩阵必须是4x4列主序的矩阵。

#### vkCommandBuffer

```
VkCommandBuffer FG_DispatchDescription_VK::vkCommandBuffer
```

**描述**

用于录入超帧绘制指令的命令缓冲区。
