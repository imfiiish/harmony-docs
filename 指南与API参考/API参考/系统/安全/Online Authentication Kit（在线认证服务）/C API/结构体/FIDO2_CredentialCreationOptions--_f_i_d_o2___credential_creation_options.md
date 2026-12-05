---
title: "FIDO2_CredentialCreationOptions"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___credential_creation_options
fileName: _f_i_d_o2___credential_creation_options
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# FIDO2_CredentialCreationOptions

#### 概述

凭据请求的选项。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FIDO2_CredentialMediationRequirement](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_credentialmediationrequirement-1) [mediation](#mediation) | 该操作是否需要用户参与。 |
| [FIDO2_PublicKeyCredentialCreationOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_creation_options) [publicKey](#publickey) | publicKey凭证请求的选项。 |

#### 结构体成员变量说明

#### mediation

```
FIDO2_CredentialMediationRequirement FIDO2_CredentialCreationOptions::mediation
```

**描述**

操作是否需要用户参与。

#### publicKey

```
FIDO2_PublicKeyCredentialCreationOptions FIDO2_CredentialCreationOptions::publicKey
```

**描述**

publicKey凭证请求的选项。
