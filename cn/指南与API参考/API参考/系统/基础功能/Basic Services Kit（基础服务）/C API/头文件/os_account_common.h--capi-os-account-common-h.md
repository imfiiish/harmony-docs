---
title: "os_account_common.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-os-account-common-h
fileName: capi-os-account-common-h
lang: cn
section: "指南与API参考 > API参考 > 系统 > 基础功能 > Basic Services Kit（基础服务） > C API > 头文件"
updated: "2026-11-30 07:26:32"
---
# os_account_common.h

#### 概述

提供OsAccount接口的公共类型定义。

**库：** libos_account_ndk.so

**引用文件：** <BasicServicesKit/os_account_common.h>

**系统能力：** SystemCapability.Account.OsAccount

**起始版本：** 12

**相关模块：** [OsAccount](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-osaccount)

#### 汇总

#### 枚举

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [OsAccount_ErrCode](#osaccount_errcode) | OsAccount_ErrCode | 枚举错误码。 |

#### 枚举类型说明

#### OsAccount_ErrCode

```
enum OsAccount_ErrCode
```

**描述**

枚举错误码。

**起始版本：** 12

| 枚举项 | 描述 |
| --- | --- |
| OS_ACCOUNT_ERR_OK = 0 | 操作成功。 |
| OS_ACCOUNT_ERR_PERMISSION_DENIED = 201 | 没有权限。 **起始版本：** 26.0.0 |
| OS_ACCOUNT_ERR_INTERNAL_ERROR = 12300001 | 内部错误。 |
| OS_ACCOUNT_ERR_INVALID_PARAMETER = 12300002 | 无效的参数。 |
| OS_ACCOUNT_ERR_ACCOUNT_NOT_FOUND = 12300003 | 账号不存在。 **起始版本：** 26.0.0 |
| OS_ACCOUNT_ERR_RESTRICTED_ACCOUNT = 12300008 | 受限账号。 **起始版本：** 26.0.0 |
