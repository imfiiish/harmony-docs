---
title: "XEG_SpatialUpscaleCreateInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscalecreateinfo
fileName: xengine-kit-xeg-spatialupscalecreateinfo
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_SpatialUpscaleCreateInfo

#### Overview

Describes the information about creating an [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object. When the information in the struct changes, a new [XEG_SpatialUpscale](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_spatialupscale) object needs to be created.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_spatial_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-spatial-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkExtent2D [inputSize](#inputsize) | Size of the upscaling input image. The size must be the same as that of VkImageView of the upscaling input image. Otherwise, undefined problems may occur, such as upscaling failure and program crash. |
| VkRect2D [inputRegion](#inputregion) | Sampling region of the upscaling input image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, rendering may fail or the rendering effect may not meet the expectation. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region. |
| VkExtent2D [outputSize](#outputsize) | Size of the upscaling output image. The size must be the same as that of VkImageView of the upscaling result. Otherwise, undefined problems may occur, such as upscaling failure and program crash. |
| VkRect2D [outputRegion](#outputregion) | Drawing region of the upscaling output image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, rendering may fail or the rendering effect may not meet the expectation. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region. |
| VkFormat [format](#format) | Format of the upscaling input image. |
| float [sharpness](#sharpness) | Upscaling sharpening parameter. The recommended value range is [0.0, 1.0]. The sharpness needs to be adjusted for images of different styles. Otherwise, over-sharpening will occur, for example, the image has a lot of noises. |

#### Struct Member Variable Description

#### format

```
VkFormat XEG_SpatialUpscaleCreateInfo::format
```

**Description**

Format of the upscaling input image.

#### inputRegion

```
VkRect2D XEG_SpatialUpscaleCreateInfo::inputRegion
```

**Description**

Sampling region of the upscaling input image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, rendering may fail or the rendering effect may not meet the expectation. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region.

#### inputSize

```
VkExtent2D XEG_SpatialUpscaleCreateInfo::inputSize
```

**Description**

Size of the upscaling input image. The size must be the same as that of VkImageView of the upscaling input image. Otherwise, undefined problems may occur, such as upscaling failure and program crash.

#### outputRegion

```
VkRect2D XEG_SpatialUpscaleCreateInfo::outputRegion
```

**Description**

Drawing region of the upscaling output image. The value of this parameter must be greater than **0** and less than or equal to the size of the image. Otherwise, rendering may fail or the rendering effect may not meet the expectation. This parameter has two structs: VkOffset2D offset and VkExtent2D extent, where offset defines the X and Y coordinates of the upper left corner of the image region, and extent defines the width and height of the image region.

#### outputSize

```
VkExtent2D XEG_SpatialUpscaleCreateInfo::outputSize
```

**Description**

Size of the upscaling output image. The size must be the same as that of VkImageView of the upscaling result. Otherwise, undefined problems may occur, such as upscaling failure and program crash.

#### sharpness

```
float XEG_SpatialUpscaleCreateInfo::sharpness
```

**Description**

Upscaling sharpening parameter. The recommended value range is [0.0, 1.0]. The sharpness needs to be adjusted for images of different styles. Otherwise, over-sharpening will occur, for example, the image has a lot of noises.
