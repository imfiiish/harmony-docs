---
title: "FG_ImageSync_VK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-image-sync-vk
fileName: fg-image-sync-vk
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_ImageSync_VK

#### Overview

Describes the synchronization status information about the input and output images for frame generation. It is used to create a memory barrier for the images.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_vk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-vk-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkAccessFlagBits [accessMask](#accessmask) | Bitmask specifying memory access types that will participate in a memory dependency. |
| VkImageLayout [layout](#layout) | Layout of image and image subresources. |
| VkPipelineStageFlagBits [stages](#stages) | Bitmask specifying pipeline stages. |

#### Struct Member Variable Description

#### accessMask

```
VkAccessFlagBits FG_ImageSync_VK::accessMask
```

**Description**

Bitmask specifying memory access types that will participate in a memory dependency.

#### layout

```
VkImageLayout FG_ImageSync_VK::layout
```

**Description**

Layout of image and image subresources.

#### stages

```
VkPipelineStageFlagBits FG_ImageSync_VK::stages
```

**Description**

Bitmask specifying pipeline stages.
