---
title: "VkImportNativeBufferInfoOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vkimportnativebufferinfoohos
fileName: capi-vulkan-vkimportnativebufferinfoohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkImportNativeBufferInfoOHOS

```
typedef struct VkImportNativeBufferInfoOHOS {...} VkImportNativeBufferInfoOHOS
```

#### Overview

The struct describes the pointer to an OH_NativeBuffer struct.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. |
| const void* pNext | Pointer to the next-level struct. |
| struct [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-oh-nativebuffer)* buffer | Pointer to an OH_NativeBuffer struct. |
