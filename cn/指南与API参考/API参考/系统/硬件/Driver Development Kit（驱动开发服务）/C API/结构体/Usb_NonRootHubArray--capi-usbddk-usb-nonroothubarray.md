---
title: "Usb_NonRootHubArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usb-nonroothubarray
fileName: capi-usbddk-usb-nonroothubarray
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Usb_NonRootHubArray

```
typedef struct Usb_NonRootHubArray {...} Usb_NonRootHubArray
```

#### 概述

非根集线器数组，用于存放[OH_Usb_GetNonRootHubs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getnonroothubs)接口获取到的非根集线器设备ID数组和数量。开发者申请非根集线器ID数组，使用完结构体后需释放申请的内存，否则会造成资源泄漏。

**起始版本：** 26.0.0

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint64_t* nonRootHubIds | 开发者申请好的非根集线器设备ID数组首地址，申请的数组大小建议不超过128，以避免过度占用内存。非根USB集线器设备ID由总线号左移32位加上设备地址构造而成。 |
| uint32_t num | 实际返回的非根集线器数量，根据数量遍历nonRootHubIds获得非根集线器设备ID。当该值为0时，表示不存在非根集线器设备。 |
