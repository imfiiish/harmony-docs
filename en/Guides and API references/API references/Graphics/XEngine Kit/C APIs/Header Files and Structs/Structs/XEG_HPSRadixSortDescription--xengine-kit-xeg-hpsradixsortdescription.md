---
title: "XEG_HPSRadixSortDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-hpsradixsortdescription
fileName: xengine-kit-xeg-hpsradixsortdescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_HPSRadixSortDescription

#### Overview

Describes the information required when the [XEG_HPS_RADIX_SORT_EXTENSION_NAME](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_hps_radix_sort_extension_name) extension is used for sorting.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_hps.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-hps-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_RADIX_SORT_DESCRIPTION**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| VkBuffer [sortCount](#sortcount) | Buffer that stores the number of indexes to be sorted. The number value is read from bit 0 of the buffer. |
| VkBuffer [keyBuffer](#keybuffer) | Buffer for storing key values used for sorting. The data format is a 32-bit unsigned integer. |
| VkBuffer [indexBuffer](#indexbuffer) | Buffer for storing values to be sorted. The data format is a 32-bit unsigned integer. |

#### Struct Member Variable Description

#### indexBuffer

```
VkBuffer XEG_HPSRadixSortDescription::indexBuffer
```

**Description**

Buffer for storing values to be sorted. The data format is a 32-bit unsigned integer.

#### keyBuffer

```
VkBuffer XEG_HPSRadixSortDescription::keyBuffer
```

**Description**

Buffer for storing key values used for sorting. The data format is a 32-bit unsigned integer.

#### pNext

```
const void* XEG_HPSRadixSortDescription::pNext
```

**Description**

Pointer to the extension structure.

#### sortCount

```
VkBuffer XEG_HPSRadixSortDescription::sortCount
```

**Description**

Buffer that stores the number of indexes to be sorted. The number value is read from bit 0 of the buffer.

#### sType

```
XEG_StructureType XEG_HPSRadixSortDescription::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_HPS_RADIX_SORT_DESCRIPTION**.
