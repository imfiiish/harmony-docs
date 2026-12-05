---
title: "UsbDdkInterface"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbddkinterface
fileName: capi-usbddk-usbddkinterface
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# UsbDdkInterface

```
typedef struct UsbDdkInterface {...} UsbDdkInterface
```

#### 概述

USB接口，是特定接口下备用设置的集合。

**起始版本：** 10

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t numAltsetting | USB接口的备用设置数量。 |
| [struct UsbDdkInterfaceDescriptor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbddkinterfacedescriptor)* altsetting | USB接口的备用设置数组的指针，数组的长度由numAltsetting指定。 |
