---
title: "XEG_NeuralUpscaleCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-neuralupscalecreateinfo
fileName: xengine-kit-xeg-neuralupscalecreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_NeuralUpscaleCreateInfo

#### Overview

Describes the information about creating an [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object. When the information in the struct changes, a new [XEG_NeuralUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neuralupscale) object needs to be created.

**Since:** 26.0.0

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_neural_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-neural-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. If there is no extension structure, set this parameter to **nullptr**. |
| VkExtent2D [inputSize](#inputsize) | Size of the upscaling input image. The size must be the same as that of VkimageView of the upscaling input image. Otherwise, problems such as upscaling failure and program crash may occur. |
| VkRect2D [inputRegion](#inputregion) | Sampling region of the upscaling input image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, problems such as unexpected rendering effect and rendering failure may occur. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region. |
| VkExtent2D [outputSize](#outputsize) | Size of the upscaling output image. The size must be the same as that of VkimageView of the upscaling result. Otherwise, problems such as upscaling failure and program crash may occur. |
| VkRect2D [outputRegion](#outputregion) | Drawing region of the upscaling output image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, problems such as unexpected rendering effect and rendering failure may occur. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region. |
| VkFormat [outputFormat](#outputformat) | Format of the upscaling output image. |

#### Struct Member Variable Description

#### sType

```
XEG_StructureType XEG_NeuralUpscaleCreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NEURAL_UPSCALE_CREATE_INFO**.

#### pNext

```
const void* XEG_NeuralUpscaleCreateInfo::pNext
```

**Description**

Pointer to the extension structure. If there is no extension structure, set this parameter to **nullptr**.

#### inputSize

```
VkExtent2D XEG_NeuralUpscaleCreateInfo::inputSize
```

**Description**

Size of the upscaling input image. The size must be the same as that of VkimageView of the upscaling input image. Otherwise, problems such as upscaling failure and program crash may occur.

#### inputRegion

```
VkRect2D XEG_NeuralUpscaleCreateInfo::inputRegion
```

**Description**

Sampling region of the upscaling input image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, problems such as unexpected rendering effect and rendering failure may occur. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region.

#### outputSize

```
VkExtent2D XEG_NeuralUpscaleCreateInfo::outputSize
```

**Description**

Size of the upscaling output image. The size must be the same as that of VkimageView of the upscaling result. Otherwise, problems such as upscaling failure and program crash may occur.

#### outputRegion

```
VkRect2D XEG_NeuralUpscaleCreateInfo::outputRegion
```

**Description**

Drawing region of the upscaling output image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, problems such as unexpected rendering effect and rendering failure may occur. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region.

#### outputFormat

```
VkFormat XEG_NeuralUpscaleCreateInfo::outputFormat
```

**Description**

Format of the upscaling output image.
