---
title: "XEG_NNGICreateInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngicreateinfo
fileName: xengine-kit-xeg-nngicreateinfo
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# XEG_NNGICreateInfo

#### 概述

此结构体描述创建具有NNGI特性的[XEG_RTGI](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi)对象的信息，当结构体中的信息变化时，需要创建新的[XEG_RTGI](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi)对象。

**起始版本：** 6.0.0(20)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

**所在头文件：** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| XEG_StructureType [sType](#stype) | 识别此结构的[XEG_StructureType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype)值，必须是XEG_STRUCTURE_TYPE_NNGI_CREATE_INFO。 |
| const void * [pNext](#pnext) | 指向扩展结构的指针。 |
| XEG_RTGIQualityMode [qualityMode](#qualitymode) | 输出图像的质量模式，必须为[XEG_RTGIQualityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode)中的枚举值。 |
| VkExtent2D [inferenceInputSize](#inferenceinputsize) | 推理输入图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的推理输入图像的分辨率保持一致。 |
| VkExtent2D [inferenceOutputSize](#inferenceoutputsize) | 推理输出图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的推理输出图像的分辨率保持一致，推荐使用（640，368）。 |
| VkExtent2D [trainingSize](#trainingsize) | 训练图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的训练输入和输出图像的分辨率保持一致，推荐使用（64，32）。 |

#### 结构体成员变量说明

#### inferenceInputSize

```
VkExtent2D XEG_NNGICreateInfo::inferenceInputSize
```

**描述**

推理输入图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的推理输入图像的分辨率保持一致。

#### inferenceOutputSize

```
VkExtent2D XEG_NNGICreateInfo::inferenceOutputSize
```

**描述**

推理输出图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的推理输出图像的分辨率保持一致，推荐使用（640，368）。

#### pNext

```
const void* XEG_NNGICreateInfo::pNext
```

**描述**

指向扩展结构的指针。

#### qualityMode

```
XEG_RTGIQualityMode XEG_NNGICreateInfo::qualityMode
```

**描述**

输出图像的质量模式，必须为[XEG_RTGIQualityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode)中的枚举值。

#### sType

```
XEG_StructureType XEG_NNGICreateInfo::sType
```

**描述**

识别此结构的[XEG_StructureType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype)值，必须是XEG_STRUCTURE_TYPE_NNGI_CREATE_INFO。

#### trainingSize

```
VkExtent2D XEG_NNGICreateInfo::trainingSize
```

**描述**

训练图像的分辨率，必须与[XEG_NNGIDescription](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-nngidescription)中的训练输入和输出图像的分辨率保持一致，推荐使用（64，32）。
