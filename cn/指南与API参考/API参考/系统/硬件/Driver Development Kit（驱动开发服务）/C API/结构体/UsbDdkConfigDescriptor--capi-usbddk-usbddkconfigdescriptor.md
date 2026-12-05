---
title: "UsbDdkConfigDescriptor"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbddkconfigdescriptor
fileName: capi-usbddk-usbddkconfigdescriptor
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# UsbDdkConfigDescriptor

```
typedef struct UsbDdkConfigDescriptor {...} UsbDdkConfigDescriptor
```

#### 概述

配置描述符，包含标准配置描述符和接口描述符等信息。

**起始版本：** 10

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [struct UsbConfigDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbconfigdescriptor) configDescriptor | 标准配置描述符。 |
| [struct UsbDdkInterface](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbddkinterface)* interface | 该配置所包含的接口。 |
| const uint8_t* extra | 未做解析的描述符指针，包含特定于类或供应商的描述符。 |
| uint32_t extraLength | 未做解析的描述符长度。 |
