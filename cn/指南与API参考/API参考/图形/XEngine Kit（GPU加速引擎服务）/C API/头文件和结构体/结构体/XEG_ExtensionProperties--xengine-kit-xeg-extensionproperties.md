---
title: "XEG_ExtensionProperties"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-extensionproperties
fileName: xengine-kit-xeg-extensionproperties
lang: cn
section: "指南与API参考 > API参考 > 图形 > XEngine Kit（GPU加速引擎服务） > C API > 头文件和结构体 > 结构体"
updated: "2026-11-30 07:15:37"
---
# XEG_ExtensionProperties

#### 概述

此结构体描述通过[HMS_XEG_EnumerateDeviceExtensionProperties](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#hms_xeg_enumeratedeviceextensionproperties)接口查询到的XEngine扩展特性集合。

**起始版本：** 5.0.0(12)

**相关模块：** [XEngine](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine)

**所在头文件：** [xeg_vulkan_extension.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xeg-vulkan-extension-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char [extensionName](#extensionname) [[XEG_MAX_EXTENSION_NAME_SIZE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/xengine-kit-xengine#xeg_max_extension_name_size)] | XEngine支持的扩展特性名称。 |
| uint32_t [version](#version) | XEngine支持的扩展特性版本号。 |

#### 结构体成员变量说明

#### extensionName

```
char XEG_ExtensionProperties::extensionName[XEG_MAX_EXTENSION_NAME_SIZE]
```

**描述**

XEngine支持的扩展特性名称。

#### version

```
uint32_t XEG_ExtensionProperties::version
```

**描述**

XEngine支持的扩展特性版本号。
