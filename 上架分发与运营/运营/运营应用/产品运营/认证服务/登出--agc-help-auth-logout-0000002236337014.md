---
title: "登出"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-logout-0000002236337014
fileName: agc-help-auth-logout-0000002236337014
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务"
updated: "2026-10-09 13:46:05"
---
# 登出

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/dPP-3G2GRqCLt1wyJ8YAlA/zh-cn_image_0000002748610399.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=CE7B1C5A291DB34703418E0AB0F26D5AC5436EFBF85F587BD69F56C3F12DA76D)

当用户不再使用应用，或者需要使用其他账号登录时，需要调用[Auth.signOut](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-auth-0000002273777093#section4122193119119)登出当前用户。用户一旦被登出，端侧的用户信息和Token将被清除。

```
import auth from '@hw-agconnect/auth';
import { BusinessError } from '@kit.BasicServicesKit';

auth.signOut().then(() => {
  // 登出成功
}).catch((error: BusinessError) => {
  // 登出失败
});
```
