---
title: "XEG_RTReflectionCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtreflectioncreateinfo
fileName: xengine-kit-xeg-rtreflectioncreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_RTReflectionCreateInfo

#### Overview

Describes the information about creating an [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object. When the information in the struct changes, a new [XEG_RTReflection](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtreflection) object needs to be created.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_reflection.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-reflection-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_REFLECTION_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| VkExtent2D [renderSize](#rendersize) | Size of the input image. |
| bool [enableFastTrace](#enablefasttrace) | Indicates whether to enable the fast intersection mode. Compared with the normal intersection mode, the fast intersection mode has better performance. The value **true** indicates that the fast intersection mode is enabled, and **false** indicates that the normal intersection mode is used. The default value is **false**. |

#### Struct Member Variable Description

#### enableFastTrace

```
bool XEG_RTReflectionCreateInfo::enableFastTrace
```

**Description**

Indicates whether to enable the fast intersection mode. Compared with the normal intersection mode, the fast intersection mode has better performance. The value **true** indicates that the fast intersection mode is enabled, and **false** indicates that the normal intersection mode is used. The default value is **false**.

#### pNext

```
const void* XEG_RTReflectionCreateInfo::pNext
```

**Description**

Pointer to the extension structure.

#### renderSize

```
VkExtent2D XEG_RTReflectionCreateInfo::renderSize
```

**Description**

Size of the input image.

#### sType

```
XEG_StructureType XEG_RTReflectionCreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_REFLECTION_CREATE_INFO**.
