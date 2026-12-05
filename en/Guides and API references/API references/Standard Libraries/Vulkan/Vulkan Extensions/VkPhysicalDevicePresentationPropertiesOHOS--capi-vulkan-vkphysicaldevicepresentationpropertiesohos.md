---
title: "VkPhysicalDevicePresentationPropertiesOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vkphysicaldevicepresentationpropertiesohos
fileName: capi-vulkan-vkphysicaldevicepresentationpropertiesohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkPhysicalDevicePresentationPropertiesOHOS

```
typedef struct VkPhysicalDevicePresentationPropertiesOHOS {...} VkPhysicalDevicePresentationPropertiesOHOS
```

#### Overview

Describes the parameters of the device display properties.

**Since**: 10

**Deprecated:** 23

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Structure type. |
| void* pNext | Pointer to the next-level struct. It can be null or point to the next-level struct. |
| VkBool32 sharedImage | Shared image flag. |
