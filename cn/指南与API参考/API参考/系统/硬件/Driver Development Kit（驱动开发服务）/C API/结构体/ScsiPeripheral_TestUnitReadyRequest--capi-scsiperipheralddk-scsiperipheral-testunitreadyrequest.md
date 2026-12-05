---
title: "ScsiPeripheral_TestUnitReadyRequest"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest
fileName: capi-scsiperipheralddk-scsiperipheral-testunitreadyrequest
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ScsiPeripheral_TestUnitReadyRequest

```
typedef struct ScsiPeripheral_TestUnitReadyRequest {...} ScsiPeripheral_TestUnitReadyRequest
```

#### 概述

SCSI命令（TEST UNIT READY）的请求结构体，通常用于确认逻辑单元是否就绪（逻辑单元是SCSI设备中可独立寻址的I/O操作实体）。

**起始版本：** 18

**相关模块：** [ScsiPeripheralDDK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk)

**所在头文件：** [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t control | Control字段，用于指定SCSI命令的控制信息。 |
| uint32_t timeout | 超时时间（单位：ms）。 |
