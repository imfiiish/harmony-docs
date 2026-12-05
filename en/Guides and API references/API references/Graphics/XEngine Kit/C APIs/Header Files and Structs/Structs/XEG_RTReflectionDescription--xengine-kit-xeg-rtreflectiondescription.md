---
title: "XEG_RTReflectionDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectiondescription
fileName: xengine-kit-xeg-rtreflectiondescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_RTReflectionDescription

#### Overview

Describes the input information for sending a ray intersection command.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_reflection.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-reflection-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_REFLECTION_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| VkImageView [inputRayOriginImage](#inputrayoriginimage) | Ray origin image, which cannot be empty. The format must be the float type of at least three channels. The RGB channels store the X, Y, and Z coordinates of the origin respectively. |
| VkImageView [inputRayDirectionImage](#inputraydirectionimage) | Light direction image, which cannot be empty. The format must be the float type of at least three channels. The RGB channels store the X, Y, and Z coordinates of the direction respectively. If the format is signed float, no special processing is required. If the format is unsigned float, the direction information needs to be quantized in the following manner: direction = (direction + 1.0) / 2.0. |
| VkImageView [outputReflectionInfoImage](#outputreflectioninfoimage) | Intersection result of the output reflected rays. The format must be R32G32B32A32_UINT. The intersection result packs the latest hit information of ray tracing into 128 bits. For details about the parsing method, see the description of [outputReflectionInfoImage](#outputreflectioninfoimage) in the structure member variable description. |
| VkAccelerationStructureKHR [accelerationStructure](#accelerationstructure) | Ray-traced acceleration structure of the scene. |
| float [rayMin](#raymin) | Minimum distance between the start point of a light ray and the nearest possible intersection point. The value must be non-negative and less than or equal to that of **rayMax**. |
| float [rayMax](#raymax) | Maximum distance between the start point of a light ray and the farthest possible intersection point. Any intersection beyond this range will be ignored. |
| uint32_t [reflectionCullMask](#reflectioncullmask) | Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**. |

#### Struct Member Variable Description

#### accelerationStructure

```
VkAccelerationStructureKHR XEG_RTReflectionDescription::accelerationStructure
```

**Description**

Ray-traced acceleration structure of the scene.

#### inputRayDirectionImage

```
VkImageView XEG_RTReflectionDescription::inputRayDirectionImage
```

**Description**

Light direction image, which cannot be empty. The format must be the float type of at least three channels. The RGB channels store the X, Y, and Z coordinates of the direction respectively. If the format is signed float, no special processing is required. If the format is unsigned float, the direction information needs to be quantized in the following manner: direction = (direction + 1.0) / 2.0.

#### inputRayOriginImage

```
VkImageView XEG_RTReflectionDescription::inputRayOriginImage
```

**Description**

Ray origin image, which cannot be empty. The format must be the float type of at least three channels. The RGB channels store the X, Y, and Z coordinates of the origin respectively.

#### outputReflectionInfoImage

```
VkImageView XEG_RTReflectionDescription::outputReflectionInfoImage
```

**Description**

Intersection result of the output reflected rays. The format must be R32G32B32A32_UINT. The intersection result packs the latest hit information of ray tracing into 128 bits. The parsing method is as follows:

```
uint raymiss = outputReflectionInfoImage.x & 1;
uint primitiveId = (outputReflectionInfoImage.x >> 1) & (0x3ffff);
uint instanceId = outputReflectionInfoImage.x >> 19;
vec2 barycentrics = unpackHalf2x16(outputReflectionInfoImage.z);
float hitT = uintBitsToFloat(outputReflectionInfoImage.w);
uint sbtOffset = (outputReflectionInfoImage.y >> 16);
uint geometryIndex = (outputReflectionInfoImage.y) & 0xffff;
```

#### pNext

```
const void* XEG_RTReflectionDescription::pNext
```

**Description**

Pointer to the extension structure.

#### rayMax

```
float XEG_RTReflectionDescription::rayMax
```

**Description**

Maximum distance between the start point of a light ray and the farthest possible intersection point. Any intersection beyond this range will be ignored.

#### rayMin

```
float XEG_RTReflectionDescription::rayMin
```

**Description**

Minimum distance between the start point of a light ray and the nearest possible intersection point. The value must be non-negative and less than or equal to that of **rayMax**.

#### reflectionCullMask

```
uint32_t XEG_RTReflectionDescription::reflectionCullMask
```

**Description**

Configures the **rayFlags** and **cullMask** parameters in the [rayQueryInitializeEXT](https://github.com/KhronosGroup/GLSL/blob/main/extensions/ext/GLSL_EXT_ray_query.txt) function. The upper 24 bits indicate **rayFlags**, and the lower 8 bits indicate **cullMask**.

#### sType

```
XEG_StructureType XEG_RTReflectionDescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_REFLECTION_DESCRIPTION**.
