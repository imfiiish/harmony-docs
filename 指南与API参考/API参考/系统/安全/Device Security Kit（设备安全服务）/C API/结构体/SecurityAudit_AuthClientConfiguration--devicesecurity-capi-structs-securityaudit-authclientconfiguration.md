---
title: "SecurityAudit_AuthClientConfiguration"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-structs-securityaudit-authclientconfiguration
fileName: devicesecurity-capi-structs-securityaudit-authclientconfiguration
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Device Security Kit（设备安全服务） > C API > 结构体"
updated: "2026-11-30 07:26:17"
---
# SecurityAudit_AuthClientConfiguration

#### 概述

该结构体定义了创建阻断类客户端时可配置的默认阻断策略。

**起始版本：** 26.0.0

**相关模块：** [SecurityAudit](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit)

**所在头文件：** [security_audit.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-security-audit-8h)

#### 汇总

#### 成员变量

| 名称 | 类型 | 描述 |
| --- | --- | --- |
| timeoutAuthResult | [SecurityAudit_AuthResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/devicesecurity-capi-securityaudit#securityaudit_authresult) | 设置阻断事件响应超时时的默认阻断结果。 - SECURITY_AUDIT_AUTH_RESULT_ALLOW：超时放行 - SECURITY_AUDIT_AUTH_RESULT_DENY：超时阻断 |
