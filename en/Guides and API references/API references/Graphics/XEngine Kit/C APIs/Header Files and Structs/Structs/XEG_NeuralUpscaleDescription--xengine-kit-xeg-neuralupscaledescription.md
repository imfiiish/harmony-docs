---
title: "XEG_NeuralUpscaleDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscaledescription
fileName: xengine-kit-xeg-neuralupscaledescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_NeuralUpscaleDescription

#### Overview

Describes the image information required for delivering the AI spatial upscaling rendering command.

**Since:** 26.0.0

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_neural_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-neural-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. If there is no extension structure, set this parameter to **nullptr**. |
| VkImageView [inputImage](#inputimage) | VkImageView of the upscaling input image, which must be valid. Otherwise, problems such as rendering failure and program crash may occur. |
| VkImageView [outputImage](#outputimage) | VkImageView of the upscaling output image, which must be valid and in the format specified by [XEG_NeuralUpscaleCreateInfo::outputFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo#outputformat). Otherwise, undefined behavior may occur, such as rendering failure and program crash. |
| float [sharpness](#sharpness) | Upscaling sharpening parameter. The recommended value range is [0.0, 1.0]. The sharpness needs to be adjusted for images of different styles. Otherwise, over-sharpening will occur, for example, the image has a lot of noises. |

#### Struct Member Variable Description

#### sType

```
XEG_StructureType XEG_NeuralUpscaleDescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_DESCRIPTION**.

#### pNext

```
const void* XEG_NeuralUpscaleDescription::pNext
```

**Description**

Pointer to the extension structure. If there is no extension structure, set this parameter to **nullptr**.

#### inputImage

```
VkImageView XEG_NeuralUpscaleDescription::inputImage
```

**Description**

VkImageView of the upscaling input image, which must be valid. Otherwise, problems such as rendering failure and program crash may occur.

#### outputImage

```
VkImageView XEG_NeuralUpscaleDescription::outputImage
```

**Description**

VkImageView of the upscaling output image, which must be valid and in the format specified by [XEG_NeuralUpscaleCreateInfo::outputFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo#outputformat). Otherwise, undefined behavior may occur, such as rendering failure and program crash.

#### sharpness

```
float XEG_NeuralUpscaleDescription::sharpness
```

**Description**

Upscaling sharpening parameter. The recommended value range is [0.0, 1.0]. The sharpness needs to be adjusted for images of different styles. Otherwise, over-sharpening will occur, for example, the image has a lot of noises.
