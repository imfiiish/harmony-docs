---
title: "Rcp_Credential"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_rcp___credential
fileName: _rcp___credential
lang: cn
section: "指南与API参考 > API参考 > 系统 > 网络 > Remote Communication Kit（远场通信服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# Rcp_Credential

#### 概述

服务器身份验证中使用的身份验证凭据，包括用户名和密码。

**起始版本：** 5.0.0(12)

**相关模块：** [RemoteCommunication](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/remote-communication-overview)

**所在头文件：** [rcp.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/rcp_8h)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char * [username](#username) | 凭据的用户名。默认值为""。 |
| char * [password](#password) | 凭据的密码。默认值为""。 |

#### 结构体成员变量说明

#### password

```
char* Rcp_Credential::password
```

**描述**

凭据的密码。默认值为""。

#### username

```
char* Rcp_Credential::username
```

**描述**

凭据的用户名。默认值为""。
