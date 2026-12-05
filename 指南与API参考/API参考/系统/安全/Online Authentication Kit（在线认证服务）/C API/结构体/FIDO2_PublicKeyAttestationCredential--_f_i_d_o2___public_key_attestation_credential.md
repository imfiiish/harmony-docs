---
title: "FIDO2_PublicKeyAttestationCredential"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_attestation_credential
fileName: _f_i_d_o2___public_key_attestation_credential
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# FIDO2_PublicKeyAttestationCredential

#### 概述

定义获取注册结果结构体。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_uint8_buff) [rawId](#rawid) | 原始凭据标识符。 |
| [FIDO2_AuthenticatorAttestationResponse](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___authenticator_attestation_response) [response](#response) | 认证器证明响应。 |
| [FIDO2_AuthenticatorAttachment](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_authenticatorattachment-1) [authenticatorAttachment](#authenticatorattachment) | 认证器信息（FIDO2_PLATFORM表示平台，FIDO2_CROSS_PLATFORM表示漫游）。默认值为FIDO2_PLATFORM。可选。 |
| const char * [id](#id) | 凭据的标识符。对于每种类型的凭据，标识符的要求都是不同的。 |
| const char * [type](#type) | 该属性以JSON字符串形式返回接口对象中用于指定凭据类型的插槽，该插槽用于指定此对象所表示的凭据类型。 |
| [AuthenticationExtensionsClientOutputs](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_authentication_extensions_client_outputs) [clientExtensionResults](#clientextensionresults) | 客户端扩展结果。当前版本不支持扩展，因此占位符始终为NULL，必须将clientExtensionResults键对应的值解析为{}。 |

#### 结构体成员变量说明

#### authenticatorAttachment

```
FIDO2_AuthenticatorAttachment FIDO2_PublicKeyAttestationCredential::authenticatorAttachment
```

**描述**

认证器信息（平台、漫游）。默认值为FIDO2_PLATFORM。可选。

#### clientExtensionResults

```
AuthenticationExtensionsClientOutputs FIDO2_PublicKeyAttestationCredential::clientExtensionResults
```

**描述**

客户端扩展结果。当前版本不支持扩展，因此占位符始终为NULL，必须将clientExtensionResults键对应的值解析为{}。

#### id

```
const char* FIDO2_PublicKeyAttestationCredential::id
```

**描述**

凭据的标识符。对于每种类型的凭据，标识符的要求都是不同的。

#### rawId

```
Uint8Buff FIDO2_PublicKeyAttestationCredential::rawId
```

**描述**

原始凭据标识符。

#### response

```
FIDO2_AuthenticatorAttestationResponse FIDO2_PublicKeyAttestationCredential::response
```

**描述**

认证器证明响应。

#### type

```
const char* FIDO2_PublicKeyAttestationCredential::type
```

**描述**

该属性以JSON字符串形式返回接口对象中用于指定凭据类型的插槽，该插槽用于指定此对象所表示的凭据类型。
