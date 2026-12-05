---
title: "VerifyCodeResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-verifycoderesult-0000002238622564
fileName: agc-help-auth-api-verifycoderesult-0000002238622564
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:20"
---
# VerifyCodeResult

验证码申请结果信息。

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| string | [getShortestInterval](#section9850751813)() 获取两次发送验证码的最小时间间隔。 |
| string | [getValidityPeriod](#section871618293810)() 获取验证码有效期。 |

#### Methods

#### getShortestInterval

| Method |
| --- |
| getShortestInterval(): string 获取两次发送验证码的最小时间间隔。 |

**Return**

| Type | Description |
| --- | --- |
| string | 返回最小时间间隔，单位为秒。 |

#### getValidityPeriod

| Method |
| --- |
| getValidityPeriod(): string 获取验证码有效期。 |

**Return**

| Type | Description |
| --- | --- |
| string | 返回验证码有效期，单位为秒。 |
