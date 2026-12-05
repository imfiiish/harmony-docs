---
title: "FIDO2_CredentialCreationOptionArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___credential_creation_option_array
fileName: _f_i_d_o2___credential_creation_option_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# FIDO2_CredentialCreationOptionArray

#### 概述

认证凭据的附加参数数组。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [pubKeyCredParamNum](#pubkeycredparamnum) | PubKeyCredParam参数数目。 |
| [FIDO2_PublicKeyCredentialParameters](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_parameters) * [pubKeyCredParams](#pubkeycredparams) | 认证凭据的附加参数。 |

#### 结构体成员变量说明

#### pubKeyCredParamNum

```
uint32_t FIDO2_CredentialCreationOptionArray::pubKeyCredParamNum
```

**描述**

PubKeyCredParam参数数目。

#### pubKeyCredParams

```
FIDO2_PublicKeyCredentialParameters* FIDO2_CredentialCreationOptionArray::pubKeyCredParams
```

**描述**

认证凭据的附加参数。
