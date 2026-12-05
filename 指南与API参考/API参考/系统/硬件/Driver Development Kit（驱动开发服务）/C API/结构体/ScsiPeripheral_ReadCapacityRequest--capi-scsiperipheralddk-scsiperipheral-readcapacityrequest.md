---
title: "ScsiPeripheral_ReadCapacityRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-readcapacityrequest
fileName: capi-scsiperipheralddk-scsiperipheral-readcapacityrequest
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ScsiPeripheral_ReadCapacityRequest

```
typedef struct ScsiPeripheral_ReadCapacityRequest {...} ScsiPeripheral_ReadCapacityRequest
```

#### 概述

SCSI命令（READ CAPACITY）的请求结构体，用于发送读取存储容量的命令，可帮助获取设备的逻辑块大小和总块数。

**起始版本：** 18

**相关模块：** [ScsiPeripheralDDK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk)

**所在头文件：** [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t lbAddress | 逻辑块地址，用于指定读取容量的起始逻辑块位置。取值为0时获取设备整体容量信息。 |
| uint8_t control | Control字段，用于指定SCSI命令的控制信息。 |
| uint8_t byte8 | CDB（Command Descriptor Block，命令描述符块）的第八个字节。 |
| uint32_t timeout | 超时时间（单位：ms）。 |
