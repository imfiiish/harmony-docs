---
title: "device_security_mode.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-device-security-mode-8h
fileName: devicesecurity-capi-device-security-mode-8h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Security Kit（设备安全服务） > C API > 头文件"
updated: "2026-11-30 07:25:57"
---
# device_security_mode.h

#### 概述

文件中定义了与设备安全模式相关的函数。

**引用文件：** <DeviceSecurityKit/device_security_mode.h>

**库：** libdevice_security_mode.z.so

**系统能力：** SystemCapability.Security.SafetyDetect

**起始版本：** 5.0.1(13)

**相关模块：** [DeviceSecurityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode)

#### 汇总

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef enum [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode) | 设备安全模式枚举类型定义。 |

#### 枚举

| 名称 | 描述 |
| --- | --- |
| [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) { DSM_NORMAL_MODE = 0, DSM_SECURE_SHIELD_MODE = 1 } | 设备安全模式枚举值。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [DSM_DeviceSecurityMode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#dsm_devicesecuritymode-1) [HMS_DSM_GetDeviceSecurityMode(void)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode#hms_dsm_getdevicesecuritymode) | 查询当前设备安全模式。 |
