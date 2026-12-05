---
title: "Usb_DeviceArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usb-devicearray
fileName: capi-usbddk-usb-devicearray
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Usb_DeviceArray

```
typedef struct Usb_DeviceArray {...} Usb_DeviceArray
```

#### 概述

设备ID数组，用于存放[OH_Usb_GetDevices](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getdevices)接口获取到的设备ID列表和设备数量。开发者申请设备ID数组，使用完结构体后需释放申请的内存，否则会造成资源泄漏。

**起始版本：** 18

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint64_t* deviceIds | 开发者申请好的设备ID数组首地址，申请的数组大小建议不超过128，以避免过度占用内存。 |
| uint32_t num | 实际返回的设备数量，根据数量遍历deviceIds获得设备ID。当该值为0时，表示不存在USB设备。 |
