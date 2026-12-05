---
title: "FIDO2_CapabilityArray"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___capability_array
fileName: _f_i_d_o2___capability_array
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:35"
---
# FIDO2_CapabilityArray

#### 概述

描述能力数组。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [number](#number) | 能力数组长度。 |
| [FIDO2_Capability](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_f_i_d_o2___capability) * [capability](#capability) | 能力的数组。 |

#### 结构体成员变量说明

#### capability

```
FIDO2_Capability* FIDO2_CapabilityArray::capability
```

**描述**

能力数组。

#### number

```
uint32_t FIDO2_CapabilityArray::number
```

**描述**

能力数组长度。
