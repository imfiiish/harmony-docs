---
title: "VkExternalFormatOHOS"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-vkexternalformatohos
fileName: capi-vulkan-vkexternalformatohos
lang: cn
section: "指南与API参考 > API参考 > 标准库 > Vulkan > Vulkan扩展能力"
updated: "2026-11-30 07:24:25"
---
# VkExternalFormatOHOS

```
typedef struct VkExternalFormatOHOS {...} VkExternalFormatOHOS
```

#### 概述

表示外部定义的格式标识符。

**起始版本：** 10

**相关模块：** [Vulkan](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan)

**所在头文件：** [vulkan_ohos.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-vulkan-ohos-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| VkStructureType sType | 结构体类型，值必须为VK_STRUCTURE_TYPE_EXTERNAL_FORMAT_OHOS。 |
| void* pNext | pNext为空或者下一级结构体指针。 |
| uint64_t externalFormat | 外部定义的格式标识符。 |
