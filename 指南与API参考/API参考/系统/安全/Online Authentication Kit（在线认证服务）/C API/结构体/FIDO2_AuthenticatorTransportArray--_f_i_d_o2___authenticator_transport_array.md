---
title: "FIDO2_AuthenticatorTransportArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___authenticator_transport_array
fileName: _f_i_d_o2___authenticator_transport_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:29"
---
# FIDO2_AuthenticatorTransportArray

#### 概述

认证器传输方式数组。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [transportNum](#transportnum) | 传输方式数量。 |
| [FIDO2_AuthenticatorTransport](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_authenticatortransport-1) * [transports](#transports) | 认证器传输方式。 |

#### 结构体成员变量说明

#### transportNum

```
uint32_t FIDO2_AuthenticatorTransportArray::transportNum
```

**描述**

传输方式数量。

#### transports

```
FIDO2_AuthenticatorTransport* FIDO2_AuthenticatorTransportArray::transports
```

**描述**

认证器传输方式。
