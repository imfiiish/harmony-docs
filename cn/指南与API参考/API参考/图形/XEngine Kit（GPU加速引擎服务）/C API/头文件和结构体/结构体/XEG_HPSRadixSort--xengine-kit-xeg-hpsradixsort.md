---
title: "XEG_HPSRadixSort"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort
fileName: xengine-kit-xeg-hpsradixsort
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# XEG_HPSRadixSort

#### 概述

此结构体描述HPS基数排序扩展结构信息。

**起始版本：** 6.0.0(20)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

**所在头文件：** [xeg_vulkan_hps.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-vulkan-hps-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| XEG_StructureType [sType](#stype) | 识别此结构的[XEG_StructureType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype)值，必须是XEG_STRUCTURE_TYPE_HPS_RADIX_SORT。 |
| const void * [pNext](#pnext) | 指向扩展结构的指针。 |

#### 结构体成员变量说明

#### pNext

```
const void* XEG_HPSRadixSort::pNext
```

**描述**

指向扩展结构的指针。

#### sType

```
XEG_StructureType XEG_HPSRadixSort::sType
```

**描述**

识别此结构的[XEG_StructureType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype)值，必须是XEG_STRUCTURE_TYPE_HPS_RADIX_SORT。
