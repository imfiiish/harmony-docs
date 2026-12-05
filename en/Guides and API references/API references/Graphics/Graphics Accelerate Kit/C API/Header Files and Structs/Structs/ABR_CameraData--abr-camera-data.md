---
title: "ABR_CameraData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-camera-data
fileName: abr-camera-data
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:48"
---
# ABR_CameraData

#### Overview

Describes the camera motion data of a game app's each frame. The ABR capability adaptively adjusts the buffer resolution factor according to the camera motion data.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [abr_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-base-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [ABR_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-vector3) [rotation](#rotation) | Rotation Euler angle of a camera in the world space. Value range: [0, 360] (unit: deg). If the value is not within the range, the error code **ABR_INVALID_PARAMETER** is returned. |
| [ABR_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/abr-vector3) [position](#position) | Position of a camera in the world space. |

#### Struct Member Variable Description

#### position

```
ABR_Vector3 ABR_CameraData::position
```

**Description**

Position of a camera in the world space.

#### rotation

```
ABR_Vector3 ABR_CameraData::rotation
```

**Description**

Rotation Euler angle of a camera in the world space. Value range: [0, 360] (unit: deg). If the value is not within the range, the error code **ABR_INVALID_PARAMETER** is returned.
