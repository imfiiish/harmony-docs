---
title: "SignInResult"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-signinresult-0000002273777081
fileName: agc-help-auth-api-signinresult-0000002273777081
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 认证服务API"
updated: "2026-10-09 13:46:15"
---
# SignInResult

登录结果信息。

#### Method Summary

| Qualifier and Type | Method Name and Description |
| --- | --- |
| [AuthUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuser-0000002273781645) | [getUser](#section266352765)() 返回当前登录的用户信息。 |

#### Methods

#### getUser

| Method |
| --- |
| getUser():[AuthUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuser-0000002273781645) 返回当前登录的用户信息。 |

**Return**

| Type | Description |
| --- | --- |
| [AuthUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-authuser-0000002273781645) | 当前登录的用户信息。 |

**Sample Code**

```
import auth from '@hw-agconnect/auth';

auth.signIn(credential).then(result=>{
  let user = result.getUser();
})
```
