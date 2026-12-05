---
title: "XEG_AdaptiveVRSDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-adaptivevrsdescription
fileName: xengine-kit-xeg-adaptivevrsdescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# XEG_AdaptiveVRSDescription

#### Overview

Describes the parameter information required for delivering the command for drawing the shading rate texture. The information needs to be updated for each frame.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_adaptive_vrs.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-adaptive-vrs-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| float * [reprojectionMatrix](#reprojectionmatrix) | Pointer to the re-projection matrix. The computation formula is as follows: (Projection matrix of the previous frame × Observation matrix of the previous frame) × (Inverse matrix of (Projection matrix of the current frame × Observation matrix of the current frame)). The matrix must be a 4 × 4 column-major order matrix. This parameter can be set to a null pointer. |
| VkImageView [inputColorImage](#inputcolorimage) | VkImageView of the color attachment containing the final rendering result of the rendering pipeline of the previous frame. |
| VkImageView [inputDepthImage](#inputdepthimage) | VkImageView of the depth attachment containing the rendering result of the rendering pipeline of the current frame. |
| VkImageView [outputShadingRateImage](#outputshadingrateimage) | VkImageView for generating the shading rate image information. The VkImageView needs to be created and entered by the user. |

The VkImage object for creating a VkImageView must meet the following requirements:

imageType = VK_IMAGE_TYPE_2D, extent.depth = 1, mipLevels = 1, arrayLayers = 1.

#### Struct Member Variable Description

#### inputColorImage

```
VkImageView XEG_AdaptiveVRSDescription::inputColorImage
```

**Description**

VkImageView of the color attachment containing the final rendering result of the rendering pipeline of the previous frame.

#### inputDepthImage

```
VkImageView XEG_AdaptiveVRSDescription::inputDepthImage
```

**Description**

VkImageView of the depth attachment containing the rendering result of the rendering pipeline of the current frame.

#### outputShadingRateImage

```
VkImageView XEG_AdaptiveVRSDescription::outputShadingRateImage
```

**Description**

VkImageView for generating the shading rate image information. The VkImageView needs to be created and entered by the user.

#### reprojectionMatrix

```
float* XEG_AdaptiveVRSDescription::reprojectionMatrix
```

**Description**

Pointer to the re-projection matrix. The computation formula is as follows: (Projection matrix of the previous frame × Observation matrix of the previous frame) × (Inverse matrix of (Projection matrix of the current frame × Observation matrix of the current frame)). The matrix must be a 4 × 4 column-major order matrix. This parameter can be set to a null pointer.
