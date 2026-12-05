---
title: "VkNativeBufferPropertiesOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vknativebufferpropertiesohos
fileName: capi-vulkan-vknativebufferpropertiesohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkNativeBufferPropertiesOHOS

```
typedef struct VkNativeBufferPropertiesOHOS {...} VkNativeBufferPropertiesOHOS
```

#### Overview

The struct describes the properties of the NativeBuffer.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. |
| void* pNext | Pointer to the next-level struct. |
| VkDeviceSize allocationSize | Size of the occupied memory. |
| uint32_t memoryTypeBits | Memory type. |
