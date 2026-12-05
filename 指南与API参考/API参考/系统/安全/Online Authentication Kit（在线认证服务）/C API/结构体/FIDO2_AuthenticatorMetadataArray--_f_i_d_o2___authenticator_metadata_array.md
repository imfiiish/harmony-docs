---
title: "FIDO2_AuthenticatorMetadataArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata_array
fileName: _f_i_d_o2___authenticator_metadata_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:21"
---
# FIDO2_AuthenticatorMetadataArray

#### 概述

描述支持的认证器数组。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [number](#number) | 认证器数目。 |
| [FIDO2_AuthenticatorMetadata](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___authenticator_metadata) * [authenticators](#authenticators) | 认证器支持的扩展。 |

#### 结构体成员变量说明

#### authenticators

```
FIDO2_AuthenticatorMetadata* FIDO2_AuthenticatorMetadataArray::authenticators
```

**描述**

认证器支持的扩展。

#### number

```
uint32_t FIDO2_AuthenticatorMetadataArray::number
```

**描述**

认证器数目。
