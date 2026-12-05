---
title: "FG_DispatchDescription_VK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dispatch-description-vk
fileName: fg-dispatch-description-vk
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_DispatchDescription_VK

#### Overview

Describes the parameter information required by [HMS_FG_Dispatch_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_vk). The parameter information needs to be updated for each frame. This API applies only to the Vulkan graphics API.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_vk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-vk-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-info-vk) [inputColorInfo](#inputcolorinfo) | Image instance of the real frame color buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk). |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-info-vk) [inputDepthStencilInfo](#inputdepthstencilinfo) | Image instance of the real frame depth stencil buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk). |
| [FG_ImageInfo_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-info-vk) [outputColorInfo](#outputcolorinfo) | Image instance of the predicted frame buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk). |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) [viewProj](#viewproj) | View projection matrix of real frames, that is, the matrix used for coordinate system conversion from the world space to the camera clip space. The matrix must be a 4x4 matrix in column-major order. |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) [invViewProj](#invviewproj) | Inverse view projection matrix of real frames, that is, the matrix used for coordinate system conversion from the camera clip space to the world space. The matrix must be a 4x4 matrix in column-major order. |
| VkCommandBuffer [vkCommandBuffer](#vkcommandbuffer) | Command buffer used to record frame drawing commands. |
| uint8_t [frameIdx](#frameidx) | Sequence number of the current frame. The sequence number starts from 0. The value must be less than that of **framesInFlight** in [FG_ContextDescription_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-context-description-vk). Otherwise, the error code **FG_INVALID_PARAMETER** is returned. |

#### Struct Member Variable Description

#### frameIdx

```
uint8_t FG_DispatchDescription_VK::frameIdx
```

**Description**

Sequence number of the current frame. The sequence number starts from 0. The value must be less than that of **framesInFlight** in [FG_ContextDescription_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-context-description-vk). Otherwise, the error code **FG_INVALID_PARAMETER** is returned.

#### inputColorInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::inputColorInfo
```

**Description**

Image instance of the real frame color buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk).

#### inputDepthStencilInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::inputDepthStencilInfo
```

**Description**

Image instance of the real frame depth stencil buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk).

#### invViewProj

```
FG_Mat4x4 FG_DispatchDescription_VK::invViewProj
```

**Description**

Inverse view projection matrix of real frames, that is, the matrix used for coordinate system conversion from the camera clip space to the world space. The matrix must be a 4x4 matrix in column-major order.

#### outputColorInfo

```
FG_ImageInfo_VK FG_DispatchDescription_VK::outputColorInfo
```

**Description**

Image instance of the predicted frame buffer. It is created by [HMS_FG_CreateImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_createimage_vk) and destroyed by [HMS_FG_DestroyImage_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_destroyimage_vk).

#### viewProj

```
FG_Mat4x4 FG_DispatchDescription_VK::viewProj
```

**Description**

View projection matrix of real frames, that is, the matrix used for coordinate system conversion from the world space to the camera clip space. The matrix must be a 4x4 matrix in column-major order.

#### vkCommandBuffer

```
VkCommandBuffer FG_DispatchDescription_VK::vkCommandBuffer
```

**Description**

Command buffer used to record frame drawing commands.
