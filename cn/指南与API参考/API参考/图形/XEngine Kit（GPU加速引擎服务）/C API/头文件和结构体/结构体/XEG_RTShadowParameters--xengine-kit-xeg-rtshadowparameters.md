---
title: "XEG_RTShadowParameters"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-rtshadowparameters
fileName: xengine-kit-xeg-rtshadowparameters
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# XEG_RTShadowParameters

#### 概述

光线追踪阴影（Shadow）算法参数。

**起始版本：** 6.0.0(20)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

**所在头文件：** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| float [rayTMax](#raytmax) | 阴影光线的tMax值，必须为非负数。 |
| float [rayTMin](#raytmin) | 阴影光线的tMin值，必须为非负数。 |
| float [sunDirection](#sundirection) [3] | 方向光的方向。 |
| float [raySourceAngleInDegree](#raysourceangleindegree) = 0.0f | 沿光源方向进行阴影采样的角度范围，值越大，半影区域越大。此参数的值将被限制在[0.0, 90.0]范围内。默认值为0.0。 |
| uint32_t [shadowCullMask](#shadowcullmask) = 0x5FF | 配置光线查询[rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt)函数中的rayFlags和cullMask参数，高24bit表示rayFlags，低8bit表示cullMask。 默认值为0x5FF，即 ((gl_RayFlagsOpaqueEXT \| gl_RayFlagsTerminateOnFirstHitEXT) << 8) \| 0xFF。 |
| float [shadowCullDistance](#shadowculldistance) | 阴影剔除的世界空间距离，场景中像素超过此距离时不计算阴影，必须大于0。 |
| uint32_t [rayPerPixel](#rayperpixel) = 1 | 每像素采样数，当前仅支持1spp。默认值为1。 |

#### 结构体成员变量说明

#### rayPerPixel

```
uint32_t XEG_RTShadowParameters::rayPerPixel = 1
```

**描述**

每像素采样数，当前仅支持1spp。默认值为1。

#### raySourceAngleInDegree

```
float XEG_RTShadowParameters::raySourceAngleInDegree = 0.0f
```

**描述**

沿光源方向进行阴影采样的角度范围，值越大，半影区域越大。此参数的值将被限制在[0.0, 90.0]范围内。默认值为0.0。

#### rayTMax

```
float XEG_RTShadowParameters::rayTMax
```

**描述**

阴影光线的tMax值，必须为非负数。

#### rayTMin

```
float XEG_RTShadowParameters::rayTMin
```

**描述**

阴影光线的tMin值，必须为非负数。

#### shadowCullDistance

```
float XEG_RTShadowParameters::shadowCullDistance
```

**描述**

阴影剔除的世界空间距离，场景中像素超过此距离时不计算阴影，必须大于0。

#### shadowCullMask

```
uint32_t XEG_RTShadowParameters::shadowCullMask = 0x5FF
```

**描述**

配置光线查询[rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt)函数中的rayFlags和cullMask参数，高24bit表示rayFlags，低8bit表示cullMask。 默认值为0x5FF，即 ((gl_RayFlagsOpaqueEXT | gl_RayFlagsTerminateOnFirstHitEXT) << 8) | 0xFF。

#### sunDirection

```
float XEG_RTShadowParameters::sunDirection[3]
```

**描述**

方向光的方向。
