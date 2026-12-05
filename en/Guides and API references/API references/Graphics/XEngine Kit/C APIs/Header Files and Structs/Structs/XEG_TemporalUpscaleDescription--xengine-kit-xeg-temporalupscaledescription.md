---
title: "XEG_TemporalUpscaleDescription"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-temporalupscaledescription
fileName: xengine-kit-xeg-temporalupscaledescription
lang: en
section: "Guides and API references > API references > Graphics > XEngine Kit > C APIs > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:50"
---
# XEG_TemporalUpscaleDescription

#### Overview

Describes the input information when the AI temporal upscaling rendering command is delivered.

**Since:** 5.0.0(12)

**Related module:** [XEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine)

**Header file:** [xeg_vulkan_temporal_upscale.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xeg-vulkan-temporal-upscale-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkImageView [inputImage](#inputimage) | Input image. |
| VkImageView [depthImage](#depthimage) | Depth image. |
| VkImageView [motionVectorImage](#motionvectorimage) | Motion vector image. The motion vector is computed by subtracting the X and Y values of the NDC coordinates of the previous frame from those of the current rendered pixel. The image format must be VK_FORMAT_R16G16_SFLOAT or higher. |
| VkImageView [dynamicMaskImage](#dynamicmaskimage) | Dynamic mask image of an object. The format must be VK_FORMAT_R8_UNORM or its compatible format. The valid value of the R channel is **0.0**, **0.2**, or **1.0**, where **0.0** indicates static objects, **0.2** indicates moving objects such as people, and **1.0** indicates special effects or translucent objects. |
| VkImageView [outputImage](#outputimage) | Output image. |
| float [jitterX](#jitterx) | Jitter of the camera in the X direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera. In the NDC coordinate system, the value range is [–1/width, 1/width], where width is the width (number of pixels) of **inputTexture**. |
| float [jitterY](#jittery) | Jitter of the camera in the Y direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera. In the NDC coordinate system, the value range is [–1/height, 1/height], where height is the height (number of pixels) of **inputTexture**. |
| bool [resetHistory](#resethistory) | Indicates whether to reset historical frame data. **true**: yes; **false**: no. The value **true** is recommended if upscaling is not used for historical frames but is used for the current frame. |
| float [steadyLevel](#steadylevel) | Indicates whether the picture is biased towards the current frame (less ghosting but more flickering) or historical frames (more ghosting but more stable). The value range is [0.0, 1.0]. If the value is not within this range, undefined behavior may occur, such as incorrect rendering effect or program crash. A larger value indicates a stronger bias towards historical frames. You are advised to select a proper value based on actual requirements. For example, you can set this parameter to a smaller value to reduce ghosting, or set it to a larger value to reduce flickering. The recommended value is **0.5**. |

#### Struct Member Variable Description

#### depthImage

```
VkImageView XEG_TemporalUpscaleDescription::depthImage
```

**Description**

Depth image.

#### dynamicMaskImage

```
VkImageView XEG_TemporalUpscaleDescription::dynamicMaskImage
```

**Description**

Dynamic mask image of an object. The format must be VK_FORMAT_R8_UNORM or its compatible format. The valid value of the R channel is **0.0**, **0.2**, or **1.0**, where **0.0** indicates static objects, **0.2** indicates moving objects such as people, and **1.0** indicates special effects or translucent objects.

#### inputImage

```
VkImageView XEG_TemporalUpscaleDescription::inputImage
```

**Description**

Input image.

#### jitterX

```
float XEG_TemporalUpscaleDescription::jitterX
```

**Description**

Jitter of the camera in the X direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera. In the NDC coordinate system, the value range is [–1/width, 1/width], where width is the width (number of pixels) of **inputTexture**.

#### jitterY

```
float XEG_TemporalUpscaleDescription::jitterY
```

**Description**

Jitter of the camera in the Y direction. It is usually the sub-pixel jitter applied in the pre-rendering process on which upscaling depends and is included in the projection matrix of the camera. In the NDC coordinate system, the value range is [–1/height, 1/height], where height is the height (number of pixels) of **inputTexture**.

#### motionVectorImage

```
VkImageView XEG_TemporalUpscaleDescription::motionVectorImage
```

**Description**

Motion vector image. The motion vector is computed by subtracting the X and Y values of the NDC coordinates of the previous frame from those of the current rendered pixel. The image format must be VK_FORMAT_R16G16_SFLOAT or higher.

#### outputImage

```
VkImageView XEG_TemporalUpscaleDescription::outputImage
```

**Description**

Output image.

#### resetHistory

```
bool XEG_TemporalUpscaleDescription::resetHistory
```

**Description**

Indicates whether to reset historical frame data. **true**: yes; **false**: no. The value **true** is recommended if upscaling is not used for historical frames but is used for the current frame.

#### steadyLevel

```
float XEG_TemporalUpscaleDescription::steadyLevel
```

**Description**

Indicates whether the picture is biased towards the current frame (less ghosting but more flickering) or historical frames (more ghosting but more stable). The value range is [0.0, 1.0]. If the value is not within this range, undefined behavior may occur, such as incorrect rendering effect or program crash. A larger value indicates a stronger bias towards historical frames. You are advised to select a proper value based on actual requirements. For example, you can set this parameter to a smaller value to reduce ghosting, or set it to a larger value to reduce flickering. The recommended value is **0.5**.
