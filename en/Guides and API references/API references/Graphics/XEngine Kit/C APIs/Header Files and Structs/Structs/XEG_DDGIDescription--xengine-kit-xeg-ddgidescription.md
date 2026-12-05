---
title: "XEG_DDGIDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgidescription
fileName: xengine-kit-xeg-ddgidescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_DDGIDescription

#### Overview

Describes the information required for updating the DDGI probe irradiance and rendering the output GI images.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_DDGI_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| float [viewMatrix](#viewmatrix) [16] | Camera view matrix, which must be a 4 × 4 matrix in column-major order. |
| float [projectionMatrix](#projectionmatrix) [16] | Camera projection matrix, which must be a 4 × 4 matrix in column-major order. |
| VkImageView [inputNormalImage](#inputnormalimage) | Input Gbuffer normal vector image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo). |
| VkImageView [inputDepthImage](#inputdepthimage) | Input Gbuffer depth image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo). |
| VkImageView [inputBasecolorMetallicImage](#inputbasecolormetallicimage) | Input Gbuffer base color and metallic image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo). |
| VkImageView [inputDirectionImage](#inputdirectionimage) | Input probe ray direction image, whose width and height are the number of rays emitted by probes and the number of the input probes respectively. |
| VkImageView [inputRayRadianceDistanceImage](#inputrayradiancedistanceimage) | Input image indicating the radiance at the intersection point of the rays emitted by probes and the distance, whose width and height are the number of rays emitted by the probes and the number of the input probes respectively. |
| VkImageView [inputRayHitNormalAndMetallicImage](#inputrayhitnormalandmetallicimage) | Input image indicating the normal and metalness at the intersection point of the rays emitted by probes, whose width and height are the number of rays emitted by the probes and the number of the input probes respectively. |
| VkBuffer [inputVolumeIndexAndProbeIndex](#inputvolumeindexandprobeindex) | Index information of input probes, corresponding to the information about the rays emitted by the probes. Each data record consists of two uint values (probe index/volume index). |
| uint32_t [inputProbeCount](#inputprobecount) | Number of input probes, corresponding to the number of valid data records in **inputVolumeIndexAndProbeIndex**. |
| VkBuffer [outputVolumeIndexAndProbeIndex](#outputvolumeindexandprobeindex) | Index information of output probes, indicating how the user emits rays in the next frame. Each data record consists of two uint values (probe index/volume index). |
| VkBuffer [outputProbeCount](#outputprobecount) | Number of output probes, corresponding to the number of valid data records in **outputVolumeIndexAndProbeIndex**. |
| VkImageView [outputGIImage](#outputgiimage) | Output GI 2D image. The width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo), and **VkFormat** is set to **VK_FORMAT_R8G8B8A8_UNORM**. |
| uint32_t [enableVolumeNumber](#enablevolumenumber) | Number of volumes used. The value must be less than or equal to the **numberVolume** value in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo). |
| const struct [XEG_DDGIVolumeEntryParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgivolumeentryparameters) * [pVolumeEntryParameters](#pvolumeentryparameters) | Input volume parameter information, corresponding to [XEG_DDGIVolumeEntryParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgivolumeentryparameters). The size of the struct array must be equal to the **enableVolumeNumber** value. |

#### Struct Member Variable Description

#### enableVolumeNumber

```
uint32_t XEG_DDGIDescription::enableVolumeNumber
```

**Description**

Number of volumes used. The value must be less than or equal to the **numberVolume** value in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo).

#### inputBasecolorMetallicImage

```
VkImageView XEG_DDGIDescription::inputBasecolorMetallicImage
```

**Description**

Input Gbuffer base color and metallic image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo).

#### inputDepthImage

```
VkImageView XEG_DDGIDescription::inputDepthImage
```

**Description**

Input Gbuffer depth image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo).

#### inputDirectionImage

```
VkImageView XEG_DDGIDescription::inputDirectionImage
```

**Description**

Input probe ray direction image, whose width and height are the number of rays emitted by probes and the number of the input probes respectively.

#### inputNormalImage

```
VkImageView XEG_DDGIDescription::inputNormalImage
```

**Description**

Input Gbuffer normal vector image, whose width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo).

#### inputProbeCount

```
uint32_t XEG_DDGIDescription::inputProbeCount
```

**Description**

Number of input probes, corresponding to the number of valid data records in **inputVolumeIndexAndProbeIndex**.

#### inputRayHitNormalAndMetallicImage

```
VkImageView XEG_DDGIDescription::inputRayHitNormalAndMetallicImage
```

**Description**

Input image indicating the normal and metalness at the intersection point of the rays emitted by probes, whose width and height are the number of rays emitted by the probes and the number of the input probes respectively.

#### inputRayRadianceDistanceImage

```
VkImageView XEG_DDGIDescription::inputRayRadianceDistanceImage
```

**Description**

Input image indicating the radiance at the intersection point of the rays emitted by probes and the distance, whose width and height are the number of rays emitted by the probes and the number of the input probes respectively.

#### inputVolumeIndexAndProbeIndex

```
VkBuffer XEG_DDGIDescription::inputVolumeIndexAndProbeIndex
```

**Description**

Index information of input probes, corresponding to the information about the rays emitted by the probes. Each data record consists of two uint values (probe index/volume index).

#### outputGIImage

```
VkImageView XEG_DDGIDescription::outputGIImage
```

**Description**

Output GI 2D image. The width and height must be the same as those of **viewSize** in [XEG_DDGICreateInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo), and **VkFormat** is set to **VK_FORMAT_R8G8B8A8_UNORM**.

#### outputProbeCount

```
VkBuffer XEG_DDGIDescription::outputProbeCount
```

**Description**

Number of output probes, corresponding to the number of valid data records in **outputVolumeIndexAndProbeIndex**.

#### outputVolumeIndexAndProbeIndex

```
VkBuffer XEG_DDGIDescription::outputVolumeIndexAndProbeIndex
```

**Description**

Index information of output probes, indicating how the user emits rays in the next frame. Each data record consists of two uint values (probe index/volume index).

#### pNext

```
const void* XEG_DDGIDescription::pNext
```

**Description**

Pointer to the extension structure.

#### projectionMatrix

```
float XEG_DDGIDescription::projectionMatrix[16]
```

**Description**

Camera projection matrix, which must be a 4 × 4 matrix in column-major order.

#### pVolumeEntryParameters

```
const struct XEG_DDGIVolumeEntryParameters* XEG_DDGIDescription::pVolumeEntryParameters
```

**Description**

Input volume parameter information, corresponding to [XEG_DDGIVolumeEntryParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgivolumeentryparameters). The size of the struct array must be equal to the **enableVolumeNumber** value.

#### sType

```
XEG_StructureType XEG_DDGIDescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_DDGI_DESCRIPTION**.

#### viewMatrix

```
float XEG_DDGIDescription::viewMatrix[16]
```

**Description**

Camera view matrix, which must be a 4 × 4 matrix in column-major order.
