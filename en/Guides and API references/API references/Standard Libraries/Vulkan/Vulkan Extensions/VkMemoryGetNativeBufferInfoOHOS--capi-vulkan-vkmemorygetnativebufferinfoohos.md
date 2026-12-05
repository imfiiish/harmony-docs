---
title: "VkMemoryGetNativeBufferInfoOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vkmemorygetnativebufferinfoohos
fileName: capi-vulkan-vkmemorygetnativebufferinfoohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkMemoryGetNativeBufferInfoOHOS

```
typedef struct VkMemoryGetNativeBufferInfoOHOS {...} VkMemoryGetNativeBufferInfoOHOS
```

#### Overview

The struct is used to obtain an OH_NativeBuffer from the Vulkan memory.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. The value must be **VK_STRUCTURE_TYPE_MEMORY_GET_NATIVE_BUFFER_INFO_OHOS**. |
| const void* pNext | Pointer to the next struct in the chain. The value must be nullptr. |
| VkDeviceMemory memory | VkDeviceMemory object. The value must be a valid VkDeviceMemory object. |
