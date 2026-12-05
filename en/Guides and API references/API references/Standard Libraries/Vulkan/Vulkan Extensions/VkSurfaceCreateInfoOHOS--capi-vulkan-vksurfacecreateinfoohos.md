---
title: "VkSurfaceCreateInfoOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vksurfacecreateinfoohos
fileName: capi-vulkan-vksurfacecreateinfoohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkSurfaceCreateInfoOHOS

```
typedef struct VkSurfaceCreateInfoOHOS {...} VkSurfaceCreateInfoOHOS
```

#### Overview

The struct describes the parameters required for creating a Vulkan surface.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. The value must be **VK_STRUCTURE_TYPE_SURFACE_CREATE_INFO_OHOS**. |
| const void* pNext | Pointer to the next struct in the chain. The value must be nullptr. |
| VkSurfaceCreateFlagsOHOS flags | Reserved flags. The value must be **0**. |
| [OHNativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-nativewindow)* window | Pointer to an OHNativeWindow instance. |
