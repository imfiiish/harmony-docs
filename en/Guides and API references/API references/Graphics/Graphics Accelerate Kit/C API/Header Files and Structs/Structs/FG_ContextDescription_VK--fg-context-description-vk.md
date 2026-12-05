---
title: "FG_ContextDescription_VK"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fg-context-description-vk
fileName: fg-context-description-vk
lang: en
section: "Guides and API references > API references > Graphics > Graphics Accelerate Kit > C API > Header Files and Structs > Structs"
updated: "2026-12-02 11:53:49"
---
# FG_ContextDescription_VK

#### Overview

Describes the property information required for creating a frame generation context instance [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk). This API applies only to the Vulkan graphics API.

**Since:** 5.0.0(12)

**Related module:** [GraphicsAccelerate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate)

**Header file:** [frame_generation_vk.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/frame-generation-vk-8h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkInstance [vkInstance](#vkinstance) | Vulkan instance, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk). |
| VkPhysicalDevice [vkPhysicalDevice](#vkphysicaldevice) | Vulkan physical device handle, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk). |
| VkDevice [vkDevice](#vkdevice) | Vulkan logical device handle, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk). |
| uint8_t [framesInFlight](#framesinflight) | Number of frames rendered in parallel. For example, if a frame needs to be rendered after the previous frame is sent for display, **framesInFlight** should be set to **1**. If a frame is being rendered when the previous frame is sent for display, **framesInFlight** should be set to **2**. Note: **framesInFlight** cannot be set to **0**. If the value is out of the range, the error code **FG_INVALID_PARAMETER** is returned. Value range: [1, 2] |
| PFN_vkGetInstanceProcAddr [fnVulkanLoaderFunction](#fnvulkanloaderfunction) | Function pointer that points to **vkGetInstanceProcAddr** in Vulkan. The pointer should not be null. |

#### Struct Member Variable Description

#### fnVulkanLoaderFunction

```
PFN_vkGetInstanceProcAddr FG_ContextDescription_VK::fnVulkanLoaderFunction
```

**Description**

Function pointer that points to **vkGetInstanceProcAddr** in Vulkan. The pointer should not be null.

#### framesInFlight

```
uint8_t FG_ContextDescription_VK::framesInFlight
```

**Description**

Number of frames rendered in parallel. For example, if a frame needs to be rendered after the previous frame is sent for display, **framesInFlight** should be set to **1**. If a frame is being rendered when the previous frame is sent for display, **framesInFlight** should be set to **2**. Note: **framesInFlight** cannot be set to **0**. If the value is out of the range, the error code **FG_INVALID_PARAMETER** is returned.

#### vkDevice

```
VkDevice FG_ContextDescription_VK::vkDevice
```

**Description**

Vulkan logical device handle, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk).

#### vkInstance

```
VkInstance FG_ContextDescription_VK::vkInstance
```

**Description**

Vulkan instance, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk).

#### vkPhysicalDevice

```
VkPhysicalDevice FG_ContextDescription_VK::vkPhysicalDevice
```

**Description**

Vulkan physical device handle, which must be valid throughout the entire lifecycle of [FG_Context_VK](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/_graphics_accelerate#fg_context_vk).
