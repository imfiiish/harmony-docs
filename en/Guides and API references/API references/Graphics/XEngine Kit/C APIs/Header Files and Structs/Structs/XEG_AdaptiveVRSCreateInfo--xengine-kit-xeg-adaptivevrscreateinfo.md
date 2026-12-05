---
title: "XEG_AdaptiveVRSCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrscreateinfo
fileName: xengine-kit-xeg-adaptivevrscreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_AdaptiveVRSCreateInfo

#### Overview

Describes the parameters for creating an [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object. When the information in the struct changes, a new [XEG_AdaptiveVRS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_adaptivevrs) object needs to be created.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_adaptive_vrs.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-adaptive-vrs-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkExtent2D [inputSize](#inputsize) | Image size finally rendered by the rendering pipeline of the previous frame. |
| VkRect2D [inputRegion](#inputregion) | Image region finally rendered by the rendering pipeline of the previous frame. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the rendered image region, and extent defines the width and height of the rendered image region. |
| int32_t [adaptiveTileSize](#adaptivetilesize) | Size of the rendering slice of the adaptive variable rate shading (VRS). A larger slice size indicates better performance, but the image quality deteriorates. Currently, XEngine adaptive VRS supports two specifications: 16 and 8. |
| float [errorSensitivity](#errorsensitivity) | Threshold for generating the final shading rate texture result. A larger value indicates a smaller average shading rate, that is, the performance is better but the image quality deteriorates. The value range is [0.0, 1.0]. |
| bool [flip](#flip) | Indicates whether to flip an image up and down. **true**: yes; **false**: no. |

#### Struct Member Variable Description

#### adaptiveTileSize

```
int32_t XEG_AdaptiveVRSCreateInfo::adaptiveTileSize
```

**Description**

Size of the rendering slice of the adaptive VRS. A larger slice size indicates better performance, but the image quality deteriorates. Currently, XEngine adaptive VRS supports two specifications: 16 and 8.

#### errorSensitivity

```
float XEG_AdaptiveVRSCreateInfo::errorSensitivity
```

**Description**

Threshold for generating the final shading rate texture result. A larger value indicates a smaller average shading rate, that is, the performance is better but the image quality deteriorates. The value range is [0.0, 1.0].

#### flip

```
bool XEG_AdaptiveVRSCreateInfo::flip
```

**Description**

Indicates whether to flip an image up and down. **true**: yes; **false**: no.

#### inputRegion

```
VkRect2D XEG_AdaptiveVRSCreateInfo::inputRegion
```

**Description**

Image region finally rendered by the rendering pipeline of the previous frame. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the rendered image region, and extent defines the width and height of the rendered image region.

#### inputSize

```
VkExtent2D XEG_AdaptiveVRSCreateInfo::inputSize
```

**Description**

Image size finally rendered by the rendering pipeline of the previous frame.
