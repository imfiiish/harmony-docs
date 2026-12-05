---
title: "XEG_RTAOParameters"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtaoparameters
fileName: xengine-kit-xeg-rtaoparameters
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_RTAOParameters

#### Overview

Ray-Traced Ambient Occlusion (AO) algorithm parameters.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float [rayTMax](#raytmax) | **tMax** value of the AO rays. The value must be non-negative. |
| float [rayTMin](#raytmin) | **tMin** value of the AO rays. The value must be non-negative. |
| float [aoIntensity](#aointensity) = 1.0f | AO strength. A larger value results in a stronger AO effect. The value of this parameter is within the [0.5, 1.0] range. The default value is **1.0**. |
| float [aoNormalBias](#aonormalbias) = 1.0f | Misalignment distance from the coloring point along the normal direction. This parameter is used to solve the self-occlusion error caused by precision issues when the depth value is converted to the world coordinate. The value of this parameter is within the [0.0, 1.0] range. The default value is **1.0**. |
| uint32_t [aoCullMask](#aocullmask) = 0x5FF | Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**. The default value is **0x5FF**, that is, ((gl_RayFlagsOpaqueEXT \| gl_RayFlagsTerminateOnFirstHitEXT) << 8) \| 0xFF. |
| float [aoCullDistance](#aoculldistance) | World space distance for ambient occlusion removal. Ambient occlusion is not calculated when the pixel distance in the scene exceeds this distance. The value must be greater than **0**. |
| uint32_t [rayPerPixel](#rayperpixel) = 1 | Number of samples per pixel. Currently, only 1 SPP is supported. The default value is **1**. |

#### Struct Member Variable Description

#### aoCullDistance

```
float XEG_RTAOParameters::aoCullDistance
```

**Description**

World space distance for ambient occlusion removal. Ambient occlusion is not calculated when the pixel distance in the scene exceeds this distance. The value must be greater than **0**.

#### aoCullMask

```
uint32_t XEG_RTAOParameters::aoCullMask = 0x5FF
```

**Description**

Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**. The default value is **0x5FF**, that is, ((gl_RayFlagsOpaqueEXT | gl_RayFlagsTerminateOnFirstHitEXT) << 8) | 0xFF.

#### aoIntensity

```
float XEG_RTAOParameters::aoIntensity = 1.0f
```

**Description**

AO strength. A larger value results in a stronger AO effect. The value of this parameter is within the [0.5, 1.0] range. The default value is **1.0**.

#### aoNormalBias

```
float XEG_RTAOParameters::aoNormalBias = 1.0f
```

**Description**

Misalignment distance from the coloring point along the normal direction. This parameter is used to solve the self-occlusion error caused by precision issues when the depth value is converted to the world coordinate. The value of this parameter is within the [0.0, 1.0] range. The default value is **1.0**.

#### rayPerPixel

```
uint32_t XEG_RTAOParameters::rayPerPixel = 1
```

**Description**

Number of samples per pixel. Currently, only 1 SPP is supported. The default value is **1**.

#### rayTMax

```
float XEG_RTAOParameters::rayTMax
```

**Description**

**tMax** value of the AO rays. The value must be non-negative.

#### rayTMin

```
float XEG_RTAOParameters::rayTMin
```

**Description**

**tMin** value of the AO rays. The value must be non-negative.
