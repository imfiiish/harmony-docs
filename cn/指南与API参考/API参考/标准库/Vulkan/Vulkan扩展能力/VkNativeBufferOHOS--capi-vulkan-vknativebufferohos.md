---
title: "VkNativeBufferOHOS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-vknativebufferohos
fileName: capi-vulkan-vknativebufferohos
lang: cn
section: "指南与API参考 > API参考 > 标准库 > Vulkan > Vulkan扩展能力"
updated: "2026-11-30 07:24:25"
---
# VkNativeBufferOHOS

```
typedef struct VkNativeBufferOHOS {...} VkNativeBufferOHOS
```

#### 概述

包含本地显存的参数。

**起始版本：** 10

**废弃版本：** 23

**相关模块：** [Vulkan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan)

**所在头文件：** [vulkan_ohos.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkStructureType sType | 结构体类型。 |
| const void* pNext | 下一级结构体指针，pNext为空或者下一级结构体指针。 |
| struct [OHBufferHandle*](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-ohbufferhandle) handle | 显存句柄。 |
