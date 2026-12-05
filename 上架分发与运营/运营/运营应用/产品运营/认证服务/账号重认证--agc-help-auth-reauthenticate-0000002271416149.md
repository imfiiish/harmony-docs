---
title: "账号重认证"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149
fileName: agc-help-auth-reauthenticate-0000002271416149
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务"
updated: "2026-10-09 13:46:05"
---
# 账号重认证

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/qriW5aN8SoO3K8FBc30X3g/zh-cn_image_0000002748609629.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=89A0B062B38B4B5E0861006F0010F3CE63997A8AA6D88520D3013C7036E0BD16)

对于销户、修改密码、关联账号以及重置手机账号和邮箱账号这些敏感操作，要求用户必须在5分钟内登录过应用才能执行。如果您执行敏感操作时已经登录超过5分钟，该操作会抛出AGCAuthError异常，并收到错误码为203818081的错误，这种情况下您可以先调用

AuthUser.userReauthenticate

，重认证账号后再执行敏感操作。

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then(user => {
  if (!user) {
    return;
  }
  user.userReauthenticate({
    credentialInfo: {
      kind: 'phone',
      password: 'your password',
      phoneNumber: '138********',
      countryCode: '86',
      verifyCode: 'xxxxxx'
    }
  });
});
```
