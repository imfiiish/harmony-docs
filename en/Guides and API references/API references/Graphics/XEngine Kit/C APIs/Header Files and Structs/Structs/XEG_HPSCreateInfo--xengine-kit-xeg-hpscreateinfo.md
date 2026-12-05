---
title: "XEG_HPSCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpscreateinfo
fileName: xengine-kit-xeg-hpscreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_HPSCreateInfo

#### Overview

Describes the information about creating an [XEG_HPS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps) object.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_hps.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-hps-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. The value cannot be empty. It indicates the enabled XEngine HPS extension. For example, when the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is used, the value must be specified as [XEG_HPSRadixSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort). |

#### Struct Member Variable Description

#### pNext

```
const void* XEG_HPSCreateInfo::pNext
```

**Description**

Pointer to the extension structure. The value cannot be empty. It indicates the enabled XEngine HPS extension. For example, when the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is used, the value must be specified as [XEG_HPSRadixSort](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsort).

#### sType

```
XEG_StructureType XEG_HPSCreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_CREATE_INFO**.
