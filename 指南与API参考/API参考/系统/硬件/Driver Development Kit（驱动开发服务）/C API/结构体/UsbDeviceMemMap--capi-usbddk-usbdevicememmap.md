---
title: "UsbDeviceMemMap"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbdevicememmap
fileName: capi-usbddk-usbdevicememmap
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# UsbDeviceMemMap

```
typedef struct UsbDeviceMemMap {...} UsbDeviceMemMap
```

#### 概述

设备内存映射，通过[OH_Usb_CreateDeviceMemMap](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_createdevicememmap)创建，使用映射后的缓冲区可提升数据传输性能。

**起始版本：** 10

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t* const address | 映射后的缓冲区地址。 |
| const size_t size | 缓冲区大小（单位：Byte），必须大于 0。 |
| uint32_t offset | 所使用的缓冲区的偏移量，默认为0，表示没有偏移。偏移从缓冲区地址address开始计算，offset和bufferLength之和必须小于等于缓冲区大小size。 |
| uint32_t bufferLength | 所使用的缓冲区的长度，默认等于缓冲区大小 size，表示使用全部的缓冲区。offset和bufferLength之和必须小于等于缓冲区大小size。 |
| uint32_t transferedLength | 实际传输的数据长度（单位：Byte）。 |
