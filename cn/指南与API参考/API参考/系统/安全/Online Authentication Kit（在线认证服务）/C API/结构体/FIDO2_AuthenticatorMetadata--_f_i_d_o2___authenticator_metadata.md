---
title: "FIDO2_AuthenticatorMetadata"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata
fileName: _f_i_d_o2___authenticator_metadata
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:17"
---
# FIDO2_AuthenticatorMetadata

#### 概述

认证器元数据。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_uint8_buff) [aaguid](#aaguid) | 认证器的唯一标识符。 |
| [FIDO2_Uvm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_uvm-1) [uvm](#uvm) | 支持的认证器类型。 |
| bool [isAvailable](#isavailable) | 认证器是否可用。如果返回true，则表示认证器可用；返回false，表示认证器不可用。 |

#### 结构体成员变量说明

#### aaguid

```
Uint8Buff FIDO2_AuthenticatorMetadata::aaguid
```

**描述**

认证器的唯一标识符。

#### isAvailable

```
bool FIDO2_AuthenticatorMetadata::isAvailable
```

**描述**

认证器是否可用。如果返回true，则表示认证器可用；返回false，表示认证器不可用。

#### uvm

```
FIDO2_Uvm FIDO2_AuthenticatorMetadata::uvm
```

**描述**

支持的认证器类型。
