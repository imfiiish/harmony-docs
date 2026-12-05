---
title: "FG_ImageFormat_VK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-format-vk
fileName: fg-image-format-vk
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_ImageFormat_VK

#### Overview

Describes the input and output image format information for frame generation. This API applies only to the Vulkan graphics API.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_vk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-vk-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkFormat [inputColorFormat](#inputcolorformat) | Image format of the real frame color buffer. |
| VkFormat [inputDepthStencilFormat](#inputdepthstencilformat) | Image format of the depth stencil buffer. |
| VkFormat [outputColorFormat](#outputcolorformat) | Image format of the predicted frame buffer. |

#### Struct Member Variable Description

#### inputColorFormat

```
VkFormat FG_ImageFormat_VK::inputColorFormat
```

**Description**

Image format of the real frame color buffer.

#### inputDepthStencilFormat

```
VkFormat FG_ImageFormat_VK::inputDepthStencilFormat
```

**Description**

Image format of the depth stencil buffer.

#### outputColorFormat

```
VkFormat FG_ImageFormat_VK::outputColorFormat
```

**Description**

Image format of the predicted frame buffer.
