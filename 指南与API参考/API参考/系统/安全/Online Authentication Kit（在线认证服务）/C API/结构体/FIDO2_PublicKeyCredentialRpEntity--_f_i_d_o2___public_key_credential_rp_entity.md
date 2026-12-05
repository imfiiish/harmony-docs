---
title: "FIDO2_PublicKeyCredentialRpEntity"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___public_key_credential_rp_entity
fileName: _f_i_d_o2___public_key_credential_rp_entity
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# FIDO2_PublicKeyCredentialRpEntity

#### 概述

创建新凭据时依赖方的属性。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| char * [id](#id) | 依赖方标识符。默认值为空。长度限制0到512。 |
| char * [name](#name) | 依赖方名称。 长度限制0到512。 |

#### 结构体成员变量说明

#### id

```
char* FIDO2_PublicKeyCredentialRpEntity::id
```

**描述**

依赖方标识符。

#### name

```
char* FIDO2_PublicKeyCredentialRpEntity::name
```

**描述**

依赖方名称。
