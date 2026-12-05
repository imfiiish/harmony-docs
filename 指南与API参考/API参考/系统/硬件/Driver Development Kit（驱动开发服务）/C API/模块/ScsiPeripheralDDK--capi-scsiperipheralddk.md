---
title: "ScsiPeripheralDDK"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsiperipheralddk
fileName: capi-scsiperipheralddk
lang: cn
section: "指南与API参考 > API参考 > 系统 > 硬件 > Driver Development Kit（驱动开发服务） > C API > 模块"
updated: "2026-11-30 07:26:16"
---
# ScsiPeripheralDDK

#### 概述

SCSI Peripheral DDK是为开发者提供专门用于开发SCSI设备驱动程序的套件，提供了初始化DDK、释放DDK、打开关闭设备、读写设备等接口，并声明了SCSI设备驱动的开发所需的宏、枚举变量和数据结构，使用场景包括存储设备驱动开发、磁盘阵列管理等。

**起始版本：** 18

#### 文件汇总

| 名称 | 描述 |
| --- | --- |
| [scsi_peripheral_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-api-h) | 声明用于主机侧访问SCSI设备的SCSI Peripheral DDK接口。该模块基于SCSI协议标准，通过DDK驱动服务提供SCSI设备访问能力。 |
| [scsi_peripheral_types.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-scsi-peripheral-types-h) | 提供在SCSI Peripheral DDK（驱动开发工具包）API中使用的枚举变量、结构体和宏。 |
