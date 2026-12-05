---
title: "VkExternalFormatOHOS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-vkexternalformatohos
fileName: capi-vulkan-vkexternalformatohos
lang: en
section: "Guides and API references > API references > Standard Libraries > Vulkan > Vulkan Extensions"
updated: "2026-12-02 12:00:28"
---
# VkExternalFormatOHOS

```
typedef struct VkExternalFormatOHOS {...} VkExternalFormatOHOS
```

#### Overview

The struct describes an externally defined format.

**Since**: 10

**Related module**: [Vulkan](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan)

**Header file**: [vulkan_ohos.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### Summary

#### Member Variables

| Name | Description |
| --- | --- |
| VkStructureType sType | Struct type. The value must be **VK_STRUCTURE_TYPE_EXTERNAL_FORMAT_OHOS**. |
| void* pNext | Either nullptr or a pointer to the next struct in the chain. |
| uint64_t externalFormat | Externally defined format. |
