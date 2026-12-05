---
title: "UsbControlRequestSetup"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk-usbcontrolrequestsetup
fileName: capi-usbddk-usbcontrolrequestsetup
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# UsbControlRequestSetup

```
typedef struct UsbControlRequestSetup {...} __attribute__((aligned(8))) UsbControlRequestSetup
```

#### 概述

控制传输setup包，对应USB协议中的Setup Data。

**起始版本：** 10

**相关模块：** [UsbDdk](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usbddk)

**所在头文件：** [usb_ddk_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-usb-ddk-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t bmRequestType | 请求类型。 |
| uint8_t bRequest | 具体的请求。 |
| uint16_t wValue | 具体的请求不同，其代表的含义不一样。 |
| uint16_t wIndex | 具体的请求不同，其代表的含义不一样，通常用来传递索引或者偏移量。 |
| uint16_t wLength | 如果有数据阶段的传输，其代表传输的字节个数。 |
