---
title: "ResourceManager_Configuration"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resourcemanager-resourcemanager-configuration
fileName: capi-resourcemanager-resourcemanager-configuration
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Localization Kit（本地化开发服务） > C API > 结构体"
updated: "2026-11-30 07:20:48"
---
# ResourceManager_Configuration

```
typedef struct ResourceManager_Configuration {...} ResourceManager_Configuration
```

#### 概述

设备状态的结构体。

**起始版本：** 12

**相关模块：** [resourcemanager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resourcemanager)

**所在头文件：** [resmgr_common.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resmgr-common-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [ResourceManager_Direction](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_direction) direction | 表示屏幕方向。 |
| char* locale | 表示语言、文字、国家或地区，如zh_Hans_CN。 |
| [ResourceManager_DeviceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_devicetype) deviceType | 表示设备类型。 |
| [ScreenDensity](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resmgr-common-h#screendensity) screenDensity | 表示屏幕密度。 |
| [ResourceManager_ColorMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-resmgr-common-h#resourcemanager_colormode) colorMode | 表示颜色模式。 |
| uint32_t mcc | 表示移动国家码。 |
| uint32_t mnc | 表示移动网络码。 |
| uint32_t reserved[20] | 保留属性。 |
