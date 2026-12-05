---
title: "UsbDeviceDescriptor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbdevicedescriptor
fileName: capi-usbddk-usbdevicedescriptor
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# UsbDeviceDescriptor

```
typedef struct UsbDeviceDescriptor {...} __attribute__((aligned(8))) UsbDeviceDescriptor
```

#### 概述

标准设备描述符，对应USB协议中Standard Device Descriptor。

**起始版本：** 10

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t bLength | 该描述符的大小，单位：Byte。 |
| uint8_t bDescriptorType | 描述符类型。 |
| uint16_t bcdUSB | USB协议版本号。 |
| uint8_t bDeviceClass | 由USB标准化组织（USB-IF）分配的设备类代码。 |
| uint8_t bDeviceSubClass | 由USB标准化组织（USB-IF）分配的子类代码，其值由bDeviceClass的值限定。 |
| uint8_t bDeviceProtocol | 由USB标准化组织（USB-IF）分配的协议代码，其值由bDeviceClass和bDeviceSubClass的值限定。 |
| uint8_t bMaxPacketSize0 | 端点零（控制端点）的最大包大小，只有8、16、32、64字节是合法的。 |
| uint16_t idVendor | 由USB标准化组织（USB-IF）分配的厂商编号。 |
| uint16_t idProduct | 由厂商分配的产品编号。 |
| uint16_t bcdDevice | 设备版本编号。 |
| uint8_t iManufacturer | 厂商字符串描述符的索引。 |
| uint8_t iProduct | 产品字符串描述符的索引。 |
| uint8_t iSerialNumber | 设备序列号字符串描述符的索引。 |
| uint8_t bNumConfigurations | 配置数量。 |
