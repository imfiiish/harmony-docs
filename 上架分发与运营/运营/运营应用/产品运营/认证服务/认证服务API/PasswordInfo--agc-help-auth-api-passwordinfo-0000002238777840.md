---
title: "PasswordInfo"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-passwordinfo-0000002238777840
fileName: agc-help-auth-api-passwordinfo-0000002238777840
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:20"
---
# PasswordInfo

更新密码操作相关的密码信息类。

#### Parameters

| Name | Type | Description |
| --- | --- | --- |
| password | string | 新的密码。 |
| verifyCode | string | 验证码。申请验证码时VerifyCodeAction需使用VerifyCodeAction.RESET_PASSWORD方式。 |
| providerType | [ProviderType](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-providertype-0000002273781649) | 渠道类型，'email' 、 'phone' 、 'hwid' 或 'selfBuild'。 |
