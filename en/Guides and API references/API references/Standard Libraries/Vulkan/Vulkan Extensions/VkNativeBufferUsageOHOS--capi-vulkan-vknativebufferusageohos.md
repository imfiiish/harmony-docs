---
title: "VkNativeBufferUsageOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vknativebufferusageohos
fileName: capi-vulkan-vknativebufferusageohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkNativeBufferUsageOHOS

```
typedef struct VkNativeBufferUsageOHOS {...} VkNativeBufferUsageOHOS
```

#### Overview

The struct describes the usage of the NativeBuffer.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. The value must be **VK_STRUCTURE_TYPE_NATIVE_BUFFER_USAGE_OHOS**. |
| void* pNext | Pointer to the next-level struct. |
| uint64_t OHOSNativeBufferUsage | Usage of the NativeBuffer. |
