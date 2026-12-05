---
title: "SecurityAudit_Filter"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-filter
fileName: devicesecurity-capi-structs-securityaudit-filter
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Security Kit（设备安全服务） > C API > 结构体"
updated: "2026-11-30 07:26:10"
---
# SecurityAudit_Filter

#### 概述

提供过滤条件。

**起始版本：** 6.0.0(20)

**相关模块：** [SecurityAudit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**所在头文件：** [security_audit.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| bool [isInclude](#isinclude) | TRUE: 符合条件的事件被返回给客户端。 FALSE: 符合条件的事件不被返回给客户端。 |
| [SecurityAudit_FilterType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#securityaudit_filtertype) [type](#type) | 过滤器类型。 |
| const char ** [value](#value) | 事件的过滤器的值。 |
| uint64_t [valueCount](#valuecount) | 过滤器值的数量。 |

#### 结构体成员变量说明

#### isInclude

```
bool SecurityAudit_Filter::isInclude
```

**描述**

TRUE: 符合条件的事件被返回给客户端。 FALSE: 符合条件的事件不被返回给客户端。

#### type

```
SecurityAudit_FilterType SecurityAudit_Filter::type
```

**描述**

过滤器类型。

#### value

```
const char** SecurityAudit_Filter::value
```

**描述**

事件的过滤器的值。

#### valueCount

```
uint64_t SecurityAudit_Filter::valueCount
```

**描述**

过滤器值的数量。
