---
title: "XEG_NNGICreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo
fileName: xengine-kit-xeg-nngicreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_NNGICreateInfo

#### Overview

Describes the information required for creating an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object with the NNGI feature. When the information in the struct changes, a new [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object needs to be created.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NNGI_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| XEG_RTGIQualityMode [qualityMode](#qualitymode) | Quality mode of output images, which must be an enum in [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode). |
| VkExtent2D [inferenceInputSize](#inferenceinputsize) | Resolution of inference input images, which must be the same as that of the inference input images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription). |
| VkExtent2D [inferenceOutputSize](#inferenceoutputsize) | Resolution of inference output images, which must be the same as that of the inference output images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription). The recommended resolution is (640, 368). |
| VkExtent2D [trainingSize](#trainingsize) | Resolution of training images, which must be the same as that of the training input and output images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription). The recommended resolution is (64, 32). |

#### Struct Member Variable Description

#### inferenceInputSize

```
VkExtent2D XEG_NNGICreateInfo::inferenceInputSize
```

**Description**

Resolution of inference input images, which must be the same as that of the inference input images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription).

#### inferenceOutputSize

```
VkExtent2D XEG_NNGICreateInfo::inferenceOutputSize
```

**Description**

Resolution of inference output images, which must be the same as that of the inference output images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription). The recommended resolution is (640, 368).

#### pNext

```
const void* XEG_NNGICreateInfo::pNext
```

**Description**

Pointer to the extension structure.

#### qualityMode

```
XEG_RTGIQualityMode XEG_NNGICreateInfo::qualityMode
```

**Description**

Quality mode of output images, which must be an enum in [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode).

#### sType

```
XEG_StructureType XEG_NNGICreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_NNGI_CREATE_INFO**.

#### trainingSize

```
VkExtent2D XEG_NNGICreateInfo::trainingSize
```

**Description**

Resolution of training images, which must be the same as that of the training input and output images in [XEG_NNGIDescription](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-nngidescription). The recommended resolution is (64, 32).
