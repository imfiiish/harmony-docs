---
title: "VkNativeBufferOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vknativebufferohos
fileName: capi-vulkan-vknativebufferohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkNativeBufferOHOS

```
typedef struct VkNativeBufferOHOS {...} VkNativeBufferOHOS
```

#### Overview

Describes the parameters of the native display buffer.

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
| struct [OHBufferHandle*](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohbufferhandle) handle | Device memory handle. |
