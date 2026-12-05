---
title: "OH_UsbManager_UsbConfig"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbconfig
fileName: capi-usbmanager-oh-usbmanager-usbconfig
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_UsbManager_UsbConfig

```
typedef struct OH_UsbManager_UsbConfig {...} OH_UsbManager_UsbConfig
```

#### 概述

定义USB配置。一个[OH_UsbManager_UsbDevice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbdevice)可以包含多个

**OH_UsbManager_UsbConfig**实例。

**起始版本：** 26.0.1

**相关模块：** [UsbManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager)

**所在头文件：** [ohusb_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohusb-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t id | USB配置的唯一标识。 **起始版本：** 26.0.1 |
| uint8_t attributes | 配置属性。 **起始版本：** 26.0.1 |
| uint8_t maxPower | 最大功耗，单位：mA。 **起始版本：** 26.0.1 |
| const char *name | 配置名称，可以为空。 **起始版本：** 26.0.1 |
| bool isRemoteWakeup | 是否支持远程唤醒。true表示支持远程唤醒；false表示不支持。 **起始版本：** 26.0.1 |
| bool isSelfPowered | 是否支持独立供电。true表示支持独立供电；false表示不支持。 **起始版本：** 26.0.1 |
| [OH_UsbManager_UsbInterface](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbinterface) *interfaces | 支持的接口属性。 **起始版本：** 26.0.1 |
| uint32_t interfaceCount | 配置中的接口数量。 **起始版本：** 26.0.1 |
