---
title: "VkImportNativeBufferInfoOHOS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-vkimportnativebufferinfoohos
fileName: capi-vulkan-vkimportnativebufferinfoohos
lang: cn
section: "指南与API参考 > API参考 > 标准库 > Vulkan > Vulkan扩展能力"
updated: "2026-11-30 07:24:25"
---
# VkImportNativeBufferInfoOHOS

```
typedef struct VkImportNativeBufferInfoOHOS {...} VkImportNativeBufferInfoOHOS
```

#### 概述

包含了OH_NativeBuffer结构体的指针。

**起始版本：** 10

**相关模块：** [Vulkan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan)

**所在头文件：** [vulkan_ohos.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkStructureType sType | 结构体类型。 |
| const void* pNext | 下一级结构体指针。 |
| struct [OH_NativeBuffer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-oh-nativebuffer)* buffer | OH_NativeBuffer结构体的指针。 |
