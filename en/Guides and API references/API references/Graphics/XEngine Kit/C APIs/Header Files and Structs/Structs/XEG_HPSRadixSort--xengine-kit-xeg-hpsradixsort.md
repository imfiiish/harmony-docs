---
title: "XEG_HPSRadixSort"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort
fileName: xengine-kit-xeg-hpsradixsort
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_HPSRadixSort

#### Overview

Describes the HPS radix sort extension structure information.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_hps.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-hps-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_RADIX_SORT**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |

#### Struct Member Variable Description

#### pNext

```
const void* XEG_HPSRadixSort::pNext
```

**Description**

Pointer to the extension structure.

#### sType

```
XEG_StructureType XEG_HPSRadixSort::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_RADIX_SORT**.
