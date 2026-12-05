---
title: "Token"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-token-0000002238618016
fileName: agc-help-auth-api-token-0000002238618016
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:11"
---
# Token

网关的Access Token结果信息。

#### Parameters

| Name | Type | Description |
| --- | --- | --- |
| expiration | number | 获取当前Token的有效期。 |
| tokenString | string | 获取当前网关Access Token的信息。 |

**Sample Code**

```
let token = await auth.getToken(false, Region.CN);
let tokenString = token.tokenString;
let expiration = token.expiration;
```
