---
title: "ScsiPeripheral_RequestSenseRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-requestsenserequest
fileName: capi-scsiperipheralddk-scsiperipheral-requestsenserequest
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ScsiPeripheral_RequestSenseRequest

```
typedef struct ScsiPeripheral_RequestSenseRequest {...} ScsiPeripheral_RequestSenseRequest
```

#### 概述

SCSI命令（REQUEST SENSE）的请求结构体，该命令通常用于获取设备的错误信息。

**起始版本：** 18

**相关模块：** [ScsiPeripheralDDK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk)

**所在头文件：** [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t allocationLength | Allocation length字段，指定了请求发起者（通常是主机）为响应数据准备的缓冲区大小，单位：Byte。 |
| uint8_t control | Control字段，用于指定SCSI命令的控制信息。 |
| uint8_t byte1 | CDB（Command Descriptor Block，命令描述符块）的第一个字节。 |
| uint32_t timeout | 超时时间（单位：ms）。 |
