---
title: "OH_UsbManager_UsbDevice"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbdevice
fileName: capi-usbmanager-oh-usbmanager-usbdevice
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_UsbManager_UsbDevice

```
typedef struct OH_UsbManager_UsbDevice {...} OH_UsbManager_UsbDevice
```

#### 概述

定义USB设备的扁平化表示。

**起始版本：** 26.0.1

**相关模块：** [UsbManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager)

**所在头文件：** [ohusb_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohusb-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t busNum | USB设备的总线编号。 **起始版本：** 26.0.1 |
| uint8_t devAddress | 设备在总线上的地址。 **起始版本：** 26.0.1 |
| const char *name | 设备名称，格式为<总线编号>-<设备地址>。 **起始版本：** 26.0.1 |
| const char *manufacturerName | 制造商名称。 **起始版本：** 26.0.1 |
| const char *productName | 产品名称。 **起始版本：** 26.0.1 |
| const char *version | 设备版本。 **起始版本：** 26.0.1 |
| uint16_t vendorId | 厂商ID。 **起始版本：** 26.0.1 |
| uint16_t productId | 产品ID。 **起始版本：** 26.0.1 |
| uint8_t clazz | 设备类。 **起始版本：** 26.0.1 |
| uint8_t subClass | 设备子类。 **起始版本：** 26.0.1 |
| uint8_t protocol | 设备协议。 **起始版本：** 26.0.1 |
| [OH_UsbManager_UsbConfig](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbconfig) *configs | 设备配置描述符信息。 **起始版本：** 26.0.1 |
| uint32_t configCount | 设备中的配置数量。 **起始版本：** 26.0.1 |
