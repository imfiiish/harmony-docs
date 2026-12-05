---
title: "OH_UsbManager_UsbPipe"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager-oh-usbmanager-usbpipe
fileName: capi-usbmanager-oh-usbmanager-usbpipe
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# OH_UsbManager_UsbPipe

```
typedef struct OH_UsbManager_UsbPipe {...} OH_UsbManager_UsbPipe
```

#### 概述

定义用于与已打开设备通信的USB设备管道。

**起始版本：** 26.0.1

**相关模块：** [UsbManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbmanager)

**所在头文件：** [ohusb_manager.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohusb-manager-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t busNum | 所连接设备的总线编号。 **起始版本：** 26.0.1 |
| uint8_t devAddress | 所连接设备的设备地址。 **起始版本：** 26.0.1 |
