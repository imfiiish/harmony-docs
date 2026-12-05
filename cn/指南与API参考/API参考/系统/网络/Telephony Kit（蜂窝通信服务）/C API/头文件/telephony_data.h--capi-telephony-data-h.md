---
title: "telephony_data.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-telephony-data-h
fileName: capi-telephony-data-h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Telephony Kit（蜂窝通信服务） > C API > 头文件"
updated: "2026-11-30 07:25:58"
---
# telephony_data.h

#### 概述

为电话蜂窝数据定义C接口。

**引用文件：** <telephony/cellular_data/telephony_data.h>

**库：** libtelephony_data.so

**系统能力：** SystemCapability.Telephony.CellularData

**起始版本：** 13

**相关模块：** [Telephony](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-telephony)

#### 汇总

#### 函数

| 名称 | 描述 |
| --- | --- |
| [int32_t OH_Telephony_GetDefaultCellularDataSlotId(void)](#oh_telephony_getdefaultcellulardataslotid) | 获取默认移动数据的SIM卡接口。 |

#### 函数说明

#### OH_Telephony_GetDefaultCellularDataSlotId()

```
int32_t OH_Telephony_GetDefaultCellularDataSlotId(void)
```

**描述**

获取默认移动数据的SIM卡接口。

**系统能力：** SystemCapability.Telephony.CellularData

**起始版本：** 13

**返回：**

| 类型 | 说明 |
| --- | --- |
| int32_t | 默认移动数据的卡槽（0表示卡槽1，1表示卡槽2）。 |
