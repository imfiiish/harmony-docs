---
title: "FIDO2_Capability"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___capability
fileName: _f_i_d_o2___capability
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:33"
---
# FIDO2_Capability

#### 概述

通行密钥能力的结构体。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| [FIDO2_ClientCapability](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey#fido2_clientcapability-1) [capability](#capability) | 通行密钥的能力。 |
| bool [isSupported](#issupported) | 是否支持。如果为true表示支持，false表示不支持。 |

#### 结构体成员变量说明

#### capability

```
FIDO2_ClientCapability FIDO2_Capability::capability
```

**描述**

通行密钥的能力。

#### isSupported

```
bool FIDO2_Capability::isSupported
```

**描述**

是否支持。如果为true表示支持，false表示不支持。
