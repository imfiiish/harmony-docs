---
title: "FIDO2_PublicKeyCredentialParameters"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_parameters
fileName: _f_i_d_o2___public_key_credential_parameters
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# FIDO2_PublicKeyCredentialParameters

#### 概述

认证凭据的附加参数。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FIDO2_PublicKeyCredentialType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_publickeycredentialtype-1) [type](#type) | PublicKey凭证类型。 |
| [FIDO2_Algorithm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_algorithm-1) [alg](#alg) | 凭证所使用的密码算法。 |

#### 结构体成员变量说明

#### alg

```
FIDO2_Algorithm FIDO2_PublicKeyCredentialParameters::alg
```

**描述**

凭证所使用的密码算法。

#### type

```
FIDO2_PublicKeyCredentialType FIDO2_PublicKeyCredentialParameters::type
```

**描述**

PublicKey凭证类型。
