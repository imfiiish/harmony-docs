---
title: "FG_PerFrameExtendedCameraInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-per-frame-extended-camera-info
fileName: fg-per-frame-extended-camera-info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_PerFrameExtendedCameraInfo

#### Overview

Describes extended camera information. When the translation component of the view projection matrix is very large (> 100,000), more detailed camera information can be provided for more accurate frame prediction.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) proj | Camera projection matrix, that is, the matrix used for coordinate system conversion from the view space to the clip space. |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) translatedInvViewProj | Translated inverse view projection matrix, that is, the matrix used for coordinate system conversion from the clip space to the camera-centric world space. |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) translatedView | Translated view matrix, that is, the matrix used for coordinate system conversion from the camera-centric world space to the view space. |
| [FG_Mat4x4](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-mat4x4) translatedViewProj | Translated view projection matrix, that is, the matrix used for coordinate system conversion from the camera-centric world space to the clip space. |
| [FG_Vec3D](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-vec3-d) worldPosition | Camera coordinates in the world space. |

#### Struct Member Variable Description

#### proj

```
FG_Mat4x4 FG_PerFrameExtendedCameraInfo::proj
```

**Description**

Camera projection matrix, that is, the matrix used for coordinate system conversion from the view space to the clip space.

#### translatedInvViewProj

```
FG_Mat4x4 FG_PerFrameExtendedCameraInfo::translatedInvViewProj
```

**Description**

Translated inverse view projection matrix, that is, the matrix used for coordinate system conversion from the clip space to the camera-centric world space.

#### translatedView

```
FG_Mat4x4 FG_PerFrameExtendedCameraInfo::translatedView
```

**Description**

Translated view matrix, that is, the matrix used for coordinate system conversion from the camera-centric world space to the view space.

#### translatedViewProj

```
FG_Mat4x4 FG_PerFrameExtendedCameraInfo::translatedViewProj
```

**Description**

Translated view projection matrix, that is, the matrix used for coordinate system conversion from the camera-centric world space to the clip space.

#### worldPosition

```
FG_Vec3D FG_PerFrameExtendedCameraInfo::worldPosition
```

**Description**

Camera coordinates in the world space.
