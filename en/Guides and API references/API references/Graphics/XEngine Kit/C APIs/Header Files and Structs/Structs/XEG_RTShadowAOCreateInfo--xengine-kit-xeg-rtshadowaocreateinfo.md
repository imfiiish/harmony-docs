---
title: "XEG_RTShadowAOCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-rtshadowaocreateinfo
fileName: xengine-kit-xeg-rtshadowaocreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_RTShadowAOCreateInfo

#### Overview

Describes the initialization information for creating an [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) instance that supports the Ray-Traced Shadow and Ambient Occlusion effects. When the information in the struct changes, a new [XEG_RTVisibleMask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_rtvisiblemask) object needs to be created.

**Since:** 6.0.0(20)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_rt_visible_mask.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-rt-visible-mask-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| XEG_StructureType [sType](#stype) | Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_SHADOWAO_CREATE_INFO**. |
| const void * [pNext](#pnext) | Pointer to the extension structure. |
| VkExtent2D [rtInputGbufferSize](#rtinputgbuffersize) | Dimensions of the input GBuffer depth and normal images. The dimensions of the depth and normal images must be the same. |
| VkExtent2D [rtShadowAOSize](#rtshadowaosize) | Dimensions of the output shadow and ambient occlusion images, which must be in the same proportion as rtInputGbufferSize. |
| bool [enableRTShadow](#enablertshadow) | Indicates whether to enable the Ray-Traced Shadow effect (**true**) or not (**false**). At least one of the shadow and ambient occlusion effects must be enabled. |
| bool [enableRTAO](#enablertao) | Indicates whether to enable the Ray-Traced Ambient Occlusion effect (**true**) or not (**false**). At least one of the shadow and ambient occlusion effects must be enabled. |
| XEG_TraversalMode [traversalMode](#traversalmode) | Traversal mode. Ray-Traced Shadow and Ambient Occlusion use the same traversal mode. |
| XEG_DenoiseQualityMode [denoiseMode](#denoisemode) | Denoising quality mode. Ray-Traced Shadow and Ambient Occlusion use the same quality mode. |
| bool [aoOnlyInShadow](#aoonlyinshadow) | This parameter takes effect only when the Ray-Traced Shadow effect is enabled. If this parameter is set to **true**, only the ambient light occlusion value of pixels in the shadow area is calculated. If this parameter is set to **false**, all pixels are calculated. |
| bool [reverseZ](#reversez) | Indicates whether depth flipping is enabled. If depth flipping is enabled, the depth at the far plane is 0. Depth flipping can help obtain a higher-precision depth value. It is recommended that it be enabled. The value **true** indicates that it is enabled, and the value **false** indicates that it is disabled. |

#### Struct Member Variable Description

#### aoOnlyInShadow

```
bool XEG_RTShadowAOCreateInfo::aoOnlyInShadow
```

**Description**

This parameter takes effect only when the Ray-Traced Shadow effect is enabled. If this parameter is set to **true**, only the ambient light occlusion value of pixels in the shadow area is calculated. If this parameter is set to **false**, all pixels are calculated.

#### denoiseMode

```
XEG_DenoiseQualityMode XEG_RTShadowAOCreateInfo::denoiseMode
```

**Description**

Denoising quality mode. Ray-Traced Shadow and Ambient Occlusion use the same quality mode.

#### enableRTAO

```
bool XEG_RTShadowAOCreateInfo::enableRTAO
```

**Description**

Indicates whether to enable the Ray-Traced Ambient Occlusion effect (**true**) or not (**false**). At least one of the shadow and ambient occlusion effects must be enabled.

#### enableRTShadow

```
bool XEG_RTShadowAOCreateInfo::enableRTShadow
```

**Description**

Indicates whether to enable the Ray-Traced Shadow effect (**true**) or not (**false**). At least one of the shadow and ambient occlusion effects must be enabled.

#### pNext

```
const void* XEG_RTShadowAOCreateInfo::pNext
```

**Description**

Pointer to the extension structure.

#### reverseZ

```
bool XEG_RTShadowAOCreateInfo::reverseZ
```

**Description**

Indicates whether depth flipping is enabled. If depth flipping is enabled, the depth at the far plane is 0. Depth flipping can help obtain a higher-precision depth value. It is recommended that it be enabled. The value **true** indicates that it is enabled, and the value **false** indicates that it is disabled.

#### rtInputGbufferSize

```
VkExtent2D XEG_RTShadowAOCreateInfo::rtInputGbufferSize
```

**Description**

Dimensions of the input GBuffer depth and normal images. The dimensions of the depth and normal images must be the same.

#### rtShadowAOSize

```
VkExtent2D XEG_RTShadowAOCreateInfo::rtShadowAOSize
```

**Description**

Dimensions of the output shadow and ambient occlusion images, which must be in the same proportion as rtInputGbufferSize.

#### sType

```
XEG_StructureType XEG_RTShadowAOCreateInfo::sType
```

**Description**

Identifies the [XEG_StructureType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_structuretype) value of this structure, which must be **XEG_STRUCTURE_TYPE_RT_SHADOWAO_CREATE_INFO**.

#### traversalMode

```
XEG_TraversalMode XEG_RTShadowAOCreateInfo::traversalMode
```

**Description**

Traversal mode. Ray-Traced Shadow and Ambient Occlusion use the same traversal mode.
