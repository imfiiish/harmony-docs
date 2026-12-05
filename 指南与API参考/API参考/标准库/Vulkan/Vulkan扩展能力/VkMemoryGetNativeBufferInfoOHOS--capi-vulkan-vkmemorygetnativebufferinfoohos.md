---
title: "VkMemoryGetNativeBufferInfoOHOS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-vkmemorygetnativebufferinfoohos
fileName: capi-vulkan-vkmemorygetnativebufferinfoohos
lang: cn
section: "指南与API参考 > API参考 > 标准库 > Vulkan > Vulkan扩展能力"
updated: "2026-11-30 07:24:25"
---
# VkMemoryGetNativeBufferInfoOHOS

```
typedef struct VkMemoryGetNativeBufferInfoOHOS {...} VkMemoryGetNativeBufferInfoOHOS
```

#### 概述

用于从Vulkan内存中获取OH_NativeBuffer。

**起始版本：** 10

**相关模块：** [Vulkan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan)

**所在头文件：** [vulkan_ohos.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkStructureType sType | 结构体类型，值必须为VK_STRUCTURE_TYPE_MEMORY_GET_NATIVE_BUFFER_INFO_OHOS。 |
| const void* pNext | 下一级结构体指针，值必须为空。 |
| VkDeviceMemory memory | VkDeviceMemory对象，值必须为一个有效的VkDeviceMemory对象。 |
