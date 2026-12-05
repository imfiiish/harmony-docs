---
title: "OH_UsbManager_UsbEndpoint"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbendpoint
fileName: capi-usbmanager-oh-usbmanager-usbendpoint
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_UsbManager_UsbEndpoint

```
typedef struct OH_UsbManager_UsbEndpoint {...} OH_UsbManager_UsbEndpoint
```

#### 概述

定义用于发送或接收数据的USB端点。端点从[OH_UsbManager_UsbInterface](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbinterface)获取。

**起始版本：** 26.0.1

**相关模块：** [UsbManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager)

**所在头文件：** [ohusb_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohusb-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t address | 端点地址。 **起始版本：** 26.0.1 |
| uint8_t attributes | 端点属性。 **起始版本：** 26.0.1 |
| uint8_t interval | 端点数据传输间隔。对于中断端点，单位为毫秒。对于等时端点，单位取决于设备速度。 **起始版本：** 26.0.1 |
| uint16_t maxPacketSize | 端点上数据包的最大大小，单位：字节。 **起始版本：** 26.0.1 |
| [OH_UsbManager_RequestDirection](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohusb-manager-h#oh_usbmanager_requestdirection) direction | 端点方向。 **起始版本：** 26.0.1 |
| uint8_t number | 端点号。 **起始版本：** 26.0.1 |
| uint8_t type | 端点类型。 **起始版本：** 26.0.1 |
| uint8_t interfaceId | 端点所属接口的唯一标识。 **起始版本：** 26.0.1 |
