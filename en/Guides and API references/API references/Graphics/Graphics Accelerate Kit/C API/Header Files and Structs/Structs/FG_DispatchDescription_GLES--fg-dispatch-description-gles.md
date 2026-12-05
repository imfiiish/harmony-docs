---
title: "FG_DispatchDescription_GLES"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-dispatch-description-gles
fileName: fg-dispatch-description-gles
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_DispatchDescription_GLES

#### Overview

Describes the parameter information required by [HMS_FG_Dispatch_GLES](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#hms_fg_dispatch_gles). The parameter information needs to be updated for each frame. This API applies only to the OpenGL ES graphics API.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_gles.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-gles-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| uint32_t [inputColor](#inputcolor) | Color buffer index of real frames. The color buffer supports the GL_RGBA8, GL_R11F_G11F_B10F, and GL_RGBA16F formats. Value range: [0, 2^32 - 1] |
| uint32_t [inputDepthStencil](#inputdepthstencil) | Depth stencil buffer index of real frames. The depth stencil buffer supports the GL_DEPTH24_STENCIL8 and GL_DEPTH32F_STENCIL8 formats. Value range: [0, 2^32 - 1] |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) [viewProj](#viewproj) | View projection matrix of real frames, that is, the matrix used for coordinate system conversion from the world space to the camera clip space. The matrix must be a 4x4 matrix in column-major order. |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) [invViewProj](#invviewproj) | Inverse view projection matrix of real frames, that is, the matrix used for coordinate system conversion from the camera clip space to the world space. The matrix must be a 4x4 matrix in column-major order. |
| uint32_t [outputColor](#outputcolor) | Predicted frame buffer index. The predicted frame buffer supports the GL_RGBA8, GL_R11F_G11F_B10F, and GL_RGBA16F formats. This predicted frame buffer needs to be created and input by you. Value range: [0, 2^32 - 1] |

#### Struct Member Variable Description

#### inputColor

```
uint32_t FG_DispatchDescription_GLES::inputColor
```

**Description**

Color buffer index of real frames. The color buffer supports the GL_RGBA8, GL_R11F_G11F_B10F, and GL_RGBA16F formats.

#### inputDepthStencil

```
uint32_t FG_DispatchDescription_GLES::inputDepthStencil
```

**Description**

Depth stencil buffer index of real frames. The depth stencil buffer supports the GL_DEPTH24_STENCIL8 and GL_DEPTH32F_STENCIL8 formats.

#### invViewProj

```
FG_Mat4x4 FG_DispatchDescription_GLES::invViewProj
```

**Description**

Inverse view projection matrix of real frames, that is, the matrix used for coordinate system conversion from the camera clip space to the world space. The matrix must be a 4x4 matrix in column-major order.

#### outputColor

```
uint32_t FG_DispatchDescription_GLES::outputColor
```

**Description**

Predicted frame buffer index. The predicted frame buffer supports the GL_RGBA8, GL_R11F_G11F_B10F, and GL_RGBA16F formats. This predicted frame buffer needs to be created and input by you.

#### viewProj

```
FG_Mat4x4 FG_DispatchDescription_GLES::viewProj
```

**Description**

View projection matrix of real frames, that is, the matrix used for coordinate system conversion from the world space to the camera clip space. The matrix must be a 4x4 matrix in column-major order.
