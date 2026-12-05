---
title: "DeviceSecurityMode"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-devicesecuritymode
fileName: devicesecurity-capi-devicesecuritymode
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Security Kit（设备安全服务） > C API > 模块"
updated: "2026-11-30 07:25:57"
---
# DeviceSecurityMode

#### 概述

DeviceSecurityMode模块用于管理设备安全模式。

**系统能力：** SystemCapability.Security.SafetyDetect

**起始版本：** 5.0.1(13)

#### 汇总

#### 文件

| 名称 | 描述 |
| --- | --- |
| [device_security_mode.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-device-security-mode-8h) | 定义与设备安全模式相关的函数。 |

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef enum [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) [DSM_DeviceSecurityMode](#dsm_devicesecuritymode) | 设备安全模式枚举类型定义。 |

#### 枚举

| 名称 | 描述 |
| --- | --- |
| [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) { DSM_NORMAL_MODE = 0, DSM_SECURE_SHIELD_MODE = 1 } | 设备安全模式枚举值。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1) [HMS_DSM_GetDeviceSecurityMode(void)](#hms_dsm_getdevicesecuritymode) | 查询当前设备安全模式。 |

#### 类型定义说明

#### DSM_DeviceSecurityMode

```
typedef enum DSM_DeviceSecurityMode DSM_DeviceSecurityMode
```

**描述**

设备安全模式枚举类型定义。

**起始版本：** 5.0.1(13)

#### 枚举类型说明

#### DSM_DeviceSecurityMode

```
enum DSM_DeviceSecurityMode
```

**描述**

枚举设备安全模式。

**起始版本：** 5.0.1(13)

| 枚举值 | 描述 |
| --- | --- |
| DSM_NORMAL_MODE | 一般模式，为设备默认的安全模式。 |
| DSM_SECURE_SHIELD_MODE | 坚盾守护模式，坚盾守护模式用于保护设备不被复杂网络攻击，此模式下部分网页的浏览功能和网络技术会受到限制。 |

#### 函数说明

#### HMS_DSM_GetDeviceSecurityMode()

```
DSM_DeviceSecurityMode HMS_DSM_GetDeviceSecurityMode(void)
```

**描述**

查询当前设备的安全模式。

**起始版本：** 5.0.1(13)

**返回：**

返回结果参见枚举类型[DSM_DeviceSecurityMode](#dsm_devicesecuritymode-1)。
