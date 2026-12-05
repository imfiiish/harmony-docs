---
title: "Uint8Buff"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/_uint8_buff
fileName: _uint8_buff
lang: cn
section: "指南与API参考 > API参考 > 系统 > 安全 > Online Authentication Kit（在线认证服务） > C API > 结构体"
updated: "2026-11-30 07:26:36"
---
# Uint8Buff

#### 概述

定义uint8_t字节流。

**起始版本：** 6.0.0(20)

**相关模块：** [FIDO2（通行密钥服务）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/passkey)

**所在头文件：** [fido2_api.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/onlineauthentication_capi_header_fido2)

#### 汇总

#### 成员变量

| 名称 | 描述 |
| --- | --- |
| uint32_t [length](#length) | 字节流的长度。 |
| uint8_t* [val](#val) | 字节流的值。 |

#### 结构体成员变量说明

#### length

```
uint32_t Uint8Buff::length
```

**描述**

字节流的长度。

#### val

```
uint8_t* Uint8Buff::val
```

**描述**

字节流的值。
