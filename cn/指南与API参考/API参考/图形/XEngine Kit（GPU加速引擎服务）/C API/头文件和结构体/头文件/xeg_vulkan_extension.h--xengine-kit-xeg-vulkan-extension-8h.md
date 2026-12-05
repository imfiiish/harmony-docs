---
title: "xeg_vulkan_extension.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-vulkan-extension-8h
fileName: xengine-kit-xeg-vulkan-extension-8h
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 头文件"
updated: "2026-11-30 07:15:37"
---
# xeg_vulkan_extension.h

#### 概述

XEngine扩展特性查询接口（Vulkan）。

**引用文件**：<xengine/xeg_vulkan_extension.h>

**库：** libxengine.so

**系统能力：** SystemCapability.Graphic.XEngine

**起始版本：** 5.0.0(12)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

#### 汇总

#### 结构体

| 名称 | 描述 |
| --- | --- |
| struct [XEG_ExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties) | 此结构体描述通过[HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties)接口查询到的XEngine扩展特性集合。 |

#### 宏定义

| 名称 | 描述 |
| --- | --- |
| [XEG_MAX_EXTENSION_NAME_SIZE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_max_extension_name_size) 256 | XEngine扩展特性名称支持的最大长度。 |

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef struct [XEG_ExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties) XEG_ExtensionProperties | 此结构体描述通过[HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties)接口查询到的XEngine扩展特性集合。 |
| typedef VkResult(VKAPI_PTR * [PFN_HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#pfn_hms_xeg_enumeratedeviceextensionproperties)) (VkPhysicalDevice physicalDevice, uint32_t *pPropertyCount, [XEG_ExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties) *pProperties) | XEngine Vulkan扩展特性查询接口函数指针定义。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| VKAPI_ATTR VkResult VKAPI_CALL [HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties) (VkPhysicalDevice physicalDevice, uint32_t *pPropertyCount, [XEG_ExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties) *pProperties) | XEngine Vulkan扩展特性查询接口。 |
