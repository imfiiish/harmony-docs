---
title: "XEG_DDGICreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-ddgicreateinfo
fileName: xengine-kit-xeg-ddgicreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_DDGICreateInfo

#### Overview

Describes the information required for creating an [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object with the DDGI feature. When the information in the struct changes, a new [XEG_RTGI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgi) object needs to be created.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rtgi.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rtgi-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_DDGI_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| XEG_RTGIQualityMode [qualityMode](#qualitymode) | Quality mode of output images, which must be an enum in [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode). |
| uint32_t [numberVolume](#numbervolume) | Maximum number of volumes to be rendered at the same time. The value range is [1, 9]. If the value is out of range, it will be limited to the nearest value within the range. |
| VkExtent2D [scaledView](#scaledview) | Scaling ratio of the rendering width and height. The value must be greater than or equal to **1**. The recommended value range is [1, 4]. A larger value indicates better performance but lower image quality. |
| VkExtent2D [viewSize](#viewsize) | Rendering width and height of output GI images. |
| bool [enableCloud](#enablecloud) | Indicates whether to enable the device-cloud mode (**true**) or not (**false**). |

#### Struct Member Variable Description

#### enableCloud

```
bool XEG_DDGICreateInfo::enableCloud
```

**Description**

Indicates whether to enable the device-cloud mode (**true**) or not (**false**).

#### numberVolume

```
uint32_t XEG_DDGICreateInfo::numberVolume
```

**Description**

Maximum number of volumes to be rendered at the same time. The value range is [1, 9]. If the value is out of range, it will be limited to the nearest value within the range.

#### pNext

```
const void* XEG_DDGICreateInfo::pNext
```

**Description**

Pointer to the extension structure.

#### qualityMode

```
XEG_RTGIQualityMode XEG_DDGICreateInfo::qualityMode
```

**Description**

Quality mode of output images, which must be an enum in [XEG_RTGIQualityMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtgiqualitymode).

#### scaledView

```
VkExtent2D XEG_DDGICreateInfo::scaledView
```

**Description**

Scaling ratio of the rendering width and height. The value must be greater than or equal to **1**. The recommended value range is [1, 4]. A larger value indicates better performance but lower image quality.

#### sType

```
XEG_StructureType XEG_DDGICreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_DDGI_CREATE_INFO**.

#### viewSize

```
VkExtent2D XEG_DDGICreateInfo::viewSize
```

**Description**

Rendering width and height of output GI images.
