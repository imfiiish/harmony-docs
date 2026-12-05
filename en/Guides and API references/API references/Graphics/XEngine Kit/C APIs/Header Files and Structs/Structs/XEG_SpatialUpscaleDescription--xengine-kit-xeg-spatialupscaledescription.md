---
title: "XEG_SpatialUpscaleDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-spatialupscaledescription
fileName: xengine-kit-xeg-spatialupscaledescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_SpatialUpscaleDescription

#### Overview

Describes the image information required for delivering the GPU spatial upscaling rendering command.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_spatial_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-spatial-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkImageView [inputImage](#inputimage) | VkImageView of the upscaling input image, which must be valid. Otherwise, undefined behavior may occur, for example, rendering fails or the program crashes. |
| VkImageView [outputImage](#outputimage) | VkImageView of the upscaling output image, which must be valid. Otherwise, undefined behavior may occur, for example, rendering fails or the program crashes. |

The VkImage object for creating a VkImageView must meet the following requirements:

imageType = VK_IMAGE_TYPE_2D, extent.depth = 1, mipLevels = 1, arrayLayers = 1.

#### Struct Member Variable Description

#### inputImage

```
VkImageView XEG_SpatialUpscaleDescription::inputImage
```

**Description**

VkImageView of the upscaling input image, which must be valid. Otherwise, undefined behavior may occur, for example, rendering fails or the program crashes.

#### outputImage

```
VkImageView XEG_SpatialUpscaleDescription::outputImage
```

**Description**

VkImageView of the upscaling output image, which must be valid. Otherwise, undefined behavior may occur, for example, rendering fails or the program crashes.
