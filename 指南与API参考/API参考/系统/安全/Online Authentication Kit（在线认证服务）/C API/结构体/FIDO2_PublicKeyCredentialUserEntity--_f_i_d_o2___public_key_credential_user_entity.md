---
title: "FIDO2_PublicKeyCredentialUserEntity"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_user_entity
fileName: _f_i_d_o2___public_key_credential_user_entity
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# FIDO2_PublicKeyCredentialUserEntity

#### 概述

创建新凭据时用户的属性。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [Uint8Buff](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_uint8_buff) [id](#id) | 凭据的标识符。 |
| char * [displayName](#displayname) | 前台显示的用户名。长度限制0到512。 |
| char * [name](#name) | 用户名。长度限制0到512。 |

#### 结构体成员变量说明

#### displayName

```
char* FIDO2_PublicKeyCredentialUserEntity::displayName
```

**描述**

前台显示的用户名。

#### id

```
Uint8Buff FIDO2_PublicKeyCredentialUserEntity::id
```

**描述**

凭据的标识符。

#### name

```
char* FIDO2_PublicKeyCredentialUserEntity::name
```

**描述**

用户名。
