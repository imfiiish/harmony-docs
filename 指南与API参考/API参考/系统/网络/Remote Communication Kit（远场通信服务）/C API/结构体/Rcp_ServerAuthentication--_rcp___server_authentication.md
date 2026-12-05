---
title: "Rcp_ServerAuthentication"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___server_authentication
fileName: _rcp___server_authentication
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:37"
---
# Rcp_ServerAuthentication

#### 概述

服务器身份验证。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Rcp_Credential](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___credential) [credential](#credential) | 服务器的凭据。 |
| [Rcp_AuthenticationType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview#rcp_authenticationtype) [authenticationType](#authenticationtype) | 服务器的身份验证类型。如果未设置，请与服务器协商。 |

#### 结构体成员变量说明

#### authenticationType

```
Rcp_AuthenticationType Rcp_ServerAuthentication::authenticationType
```

**描述**

服务器的身份验证类型。如果未设置，请与服务器协商。

#### credential

```
Rcp_Credential Rcp_ServerAuthentication::credential
```

**描述**

服务器的凭据。
