---
title: "XEG_RTShadowParameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowparameters
fileName: xengine-kit-xeg-rtshadowparameters
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_RTShadowParameters

#### Overview

Ray-Traced Shadow (Shadow) algorithm parameters.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [rayTMax](#raytmax) | **tMax** value of the Shadow rays., which must be a non-negative number. |
| float [rayTMin](#raytmin) | **tMin** value of the Shadow rays., which must be a non-negative number. |
| float [sunDirection](#sundirection) [3] | Direction of the directional light. |
| float [raySourceAngleInDegree](#raysourceangleindegree) = 0.0f | Angle range for shadow sampling along the light source direction. A larger value results in a larger half-shadow area. The value of this parameter is within the [0.0, 90.0] range. The default value is **0.0**. |
| uint32_t [shadowCullMask](#shadowcullmask) = 0x5FF | Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**. The default value is **0x5FF**, that is, ((gl_RayFlagsOpaqueEXT \| gl_RayFlagsTerminateOnFirstHitEXT) << 8) \| 0xFF. |
| float [shadowCullDistance](#shadowculldistance) | World space distance for shadow removal. Shadows are not calculated when the pixel distance in the scene exceeds this distance. The value must be greater than **0**. |
| uint32_t [rayPerPixel](#rayperpixel) = 1 | Number of samples per pixel. Currently, only 1 SPP is supported. The default value is **1**. |

#### Struct Member Variable Description

#### rayPerPixel

```
uint32_t XEG_RTShadowParameters::rayPerPixel = 1
```

**Description**

Number of samples per pixel. Currently, only 1 SPP is supported. The default value is **1**.

#### raySourceAngleInDegree

```
float XEG_RTShadowParameters::raySourceAngleInDegree = 0.0f
```

**Description**

Angle range for shadow sampling along the light source direction. A larger value results in a larger half-shadow area. The value of this parameter is within the [0.0, 90.0] range. The default value is **0.0**.

#### rayTMax

```
float XEG_RTShadowParameters::rayTMax
```

**Description**

**tMax** value of the Shadow rays., which must be a non-negative number.

#### rayTMin

```
float XEG_RTShadowParameters::rayTMin
```

**Description**

**tMin** value of the Shadow rays., which must be a non-negative number.

#### shadowCullDistance

```
float XEG_RTShadowParameters::shadowCullDistance
```

**Description**

World space distance for shadow removal. Shadows are not calculated when the pixel distance in the scene exceeds this distance. The value must be greater than **0**.

#### shadowCullMask

```
uint32_t XEG_RTShadowParameters::shadowCullMask = 0x5FF
```

**Description**

Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**. The default value is **0x5FF**, that is, ((gl_RayFlagsOpaqueEXT | gl_RayFlagsTerminateOnFirstHitEXT) << 8) | 0xFF.

#### sunDirection

```
float XEG_RTShadowParameters::sunDirection[3]
```

**Description**

Direction of the directional light.
