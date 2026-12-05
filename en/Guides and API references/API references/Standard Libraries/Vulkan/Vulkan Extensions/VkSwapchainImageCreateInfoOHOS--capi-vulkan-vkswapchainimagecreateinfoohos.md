---
title: "VkSwapchainImageCreateInfoOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vkswapchainimagecreateinfoohos
fileName: capi-vulkan-vkswapchainimagecreateinfoohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkSwapchainImageCreateInfoOHOS

```
typedef struct VkSwapchainImageCreateInfoOHOS {...} VkSwapchainImageCreateInfoOHOS
```

#### Overview

Describes the parameters required for creating an image.

**Since**: 10

**Deprecated since:** 23

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. |
| const void* pNext | Pointer to the next-level struct; **pNext** is either null or a pointer to the next-level struct. |
| VkSwapchainImageUsageFlagsOHOS usage | Usage flags of the swapchain image. |
