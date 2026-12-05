---
title: "SecurityAudit_Event"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-event
fileName: devicesecurity-capi-structs-securityaudit-event
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Security Kit（设备安全服务） > C API > 结构体"
updated: "2026-11-30 07:25:57"
---
# SecurityAudit_Event

#### 概述

定义审计事件信息。

**起始版本：** 6.0.0(20)

**相关模块：** [SecurityAudit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**所在头文件：** [security_audit.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| int64_t [eventId](#eventid) | 审计事件ID。 |
| const char * [metadata](#metadata) | 集成了事件版本号、事件接收时间、设备ID和用户ID的json字符串。 |
| const char * [content](#content) | 事件内容。 |

#### 结构体成员变量说明

#### content

```
const char* SecurityAudit_Event::content
```

**描述**

事件内容。

#### eventId

```
int64_t SecurityAudit_Event::eventId
```

**描述**

审计事件ID。

#### metadata

```
const char* SecurityAudit_Event::metadata
```

**描述**

集成了事件版本号、事件接收时间、设备ID和用户ID的json字符串。
