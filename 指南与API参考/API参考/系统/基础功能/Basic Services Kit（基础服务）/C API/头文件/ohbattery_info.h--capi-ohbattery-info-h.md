---
title: "ohbattery_info.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h
fileName: capi-ohbattery-info-h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 头文件"
updated: "2026-11-30 07:26:12"
---
# ohbattery_info.h

#### 概述

声明电池API以获取当前电池容量和电源类型的信息，定义电池相应常见事件。

**引用文件：** <BasicServicesKit/ohbattery_info.h>

**库：** libohbattery_info.so

**系统能力：** SystemCapability.PowerManager.BatteryManager.Core

**起始版本：** 13

**相关模块：** [OH_BatteryInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-oh-batteryinfo)

#### 汇总

#### 枚举

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [BatteryInfo_BatteryPluggedType](#batteryinfo_batterypluggedtype) | BatteryInfo_BatteryPluggedType | 定义插入类型。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [int32_t OH_BatteryInfo_GetCapacity()](#oh_batteryinfo_getcapacity) | 返回当前电池容量百分比。 |
| [BatteryInfo_BatteryPluggedType OH_BatteryInfo_GetPluggedType()](#oh_batteryinfo_getpluggedtype) | 返回当前插入的类型。 |

#### 变量

| 名称 | 描述 |
| --- | --- |
| static const char * COMMON_EVENT_KEY_CAPACITY = "soc" | 标识电池容量变化后发送的常见事件。 **起始版本：** 13 |
| static const char * COMMON_EVENT_KEY_CHARGE_STATE = "chargeState" | 标识充电状态更改后发送的常见事件。 **起始版本：** 13 |
| static const char * COMMON_EVENT_KEY_PLUGGED_TYPE = "pluggedType" | 标识插入类型更改后发送的常见事件。 **起始版本：** 13 |

#### 枚举类型说明

#### BatteryInfo_BatteryPluggedType

```
enum BatteryInfo_BatteryPluggedType
```

**描述**

定义插入类型。

**起始版本：** 13

| 枚举项 | 描述 |
| --- | --- |
| PLUGGED_TYPE_NONE = 0 | 电源已拔下。 |
| PLUGGED_TYPE_AC = 1 | 电源是交流充电。 |
| PLUGGED_TYPE_USB = 2 | 电源是USB DC充电。 |
| PLUGGED_TYPE_WIRELESS = 3 | 电源为无线充电。 |
| PLUGGED_TYPE_BUTT = 4 | 未知类型。 |

#### 函数说明

#### OH_BatteryInfo_GetCapacity()

```
int32_t OH_BatteryInfo_GetCapacity()
```

**描述**

返回当前电池容量百分比。

**系统能力：** SystemCapability.PowerManager.BatteryManager.Core

**起始版本：** 13

**返回：**

| 类型 | 说明 |
| --- | --- |
| int32_t | 表示当前电池电量百分比，有效取值范围为0到100之间的整数（包含0和100），返回-1则表示获取电池电量百分比失败。 |

#### OH_BatteryInfo_GetPluggedType()

```
BatteryInfo_BatteryPluggedType OH_BatteryInfo_GetPluggedType()
```

**描述**

返回当前插入的类型。

**系统能力：** SystemCapability.PowerManager.BatteryManager.Core

**起始版本：** 13

**返回：**

| 类型 | 说明 |
| --- | --- |
| [BatteryInfo_BatteryPluggedType](#batteryinfo_batterypluggedtype) | [PLUGGED_TYPE_NONE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h#batteryinfo_batterypluggedtype) 如果电源被拔下。 [PLUGGED_TYPE_AC](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h#batteryinfo_batterypluggedtype) 如果电源是AC充电。 [PLUGGED_TYPE_USB](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h#batteryinfo_batterypluggedtype) 如果电源是USB DC充电。 [PLUGGED_TYPE_WIRELESS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h#batteryinfo_batterypluggedtype) 如果电源是无线充电。 [PLUGGED_TYPE_BUTT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-ohbattery-info-h#batteryinfo_batterypluggedtype) 如果类型未知。 |
