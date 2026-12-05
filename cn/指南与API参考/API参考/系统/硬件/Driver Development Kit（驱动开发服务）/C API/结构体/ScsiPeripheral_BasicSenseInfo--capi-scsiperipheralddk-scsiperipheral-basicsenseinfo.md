---
title: "ScsiPeripheral_BasicSenseInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk-scsiperipheral-basicsenseinfo
fileName: capi-scsiperipheralddk-scsiperipheral-basicsenseinfo
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# ScsiPeripheral_BasicSenseInfo

```
typedef struct ScsiPeripheral_BasicSenseInfo {...} ScsiPeripheral_BasicSenseInfo
```

#### 概述

SCSI Sense Data的基本信息结构体，用于封装SCSI命令执行后返回的sense数据。该结构体包含响应码、状态标志位以及各类信息字段，用于驱动程序获取和分析SCSI设备的错误状态和命令执行结果。

**起始版本：** 18

**相关模块：** [ScsiPeripheralDDK](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk)

**所在头文件：** [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint8_t responseCode | 响应码。由驱动层在收到Sense Data时自动设置。 |
| bool valid | 信息有效标志位。为true时表示information和commandSpecific字段有效，为false时这些字段应被忽略。使用前应先检查此标志位以避免读取无效数据。 |
| uint64_t information | Information字段，取值遵循SCSI标准协议。 |
| uint64_t commandSpecific | Command-specific information字段，取值遵循SCSI标准协议。 |
| bool sksv | Sense key specific字段的标志位。当为true时，表示senseKeySpecific字段有效，包含sense key specific data；为false时应忽略senseKeySpecific字段。使用前应先检查此标志位以避免读取无效数据。 |
| uint32_t senseKeySpecific | Sense key specific字段，取值遵循SCSI标准协议。 |
