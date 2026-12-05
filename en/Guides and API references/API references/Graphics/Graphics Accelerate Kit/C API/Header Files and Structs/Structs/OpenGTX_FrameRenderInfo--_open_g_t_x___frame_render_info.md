---
title: "OpenGTX_FrameRenderInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___frame_render_info
fileName: _open_g_t_x___frame_render_info
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# OpenGTX_FrameRenderInfo

#### Overview

Describes the frame rendering information. This struct is passed by a game app after obtaining the frame properties. The camera matrix in this parameter is typically used to optimize the image quality effect for render layer load-reduction schemes.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [opengtx_base.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/opengtx__base_8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| [OpenGTX_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___vector3) [mainCameraPosition](#maincameraposition) | Position of the main camera. The value range of x, y, and z is [-360, 360]. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. Unit: deg |
| [OpenGTX_Vector3](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_open_g_t_x___vector3) [mainCameraRotate](#maincamerarotate) | Rotation of the main camera, including yaw, pitch, and roll. The value range of x, y, and z is [-360, 360]. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. Unit: deg |

#### Struct Member Variable Description

#### mainCameraPosition

```
OpenGTX_Vector3 OpenGTX_FrameRenderInfo::mainCameraPosition
```

**Description**

Position of the main camera. The value range of x, y, and z is [-360, 360]. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. Unit: deg

#### mainCameraRotate

```
OpenGTX_Vector3 OpenGTX_FrameRenderInfo::mainCameraRotate
```

**Description**

Rotation of the main camera, including yaw, pitch, and roll. The value range of x, y, and z is [-360, 360]. If the value is out of the range, it does not take effect and error code [401](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal#section401-parameter-check-failed) is returned. Unit: deg
