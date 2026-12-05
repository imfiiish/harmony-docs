---
title: "手机号码"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-phone-0000002271416141
fileName: agc-help-auth-login-phone-0000002271416141
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 登录"
updated: "2026-10-09 13:46:06"
---
# 手机号码

您可以在应用中集成手机账号认证方式，您的用户可以使用“手机号码+密码”或者“手机号码+验证码”的方式来登录您的应用。

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 注册

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/_a0YMcn6RW2K-Zu9fptBAA/zh-cn_image_0000002718929636.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A8C0E4A79BA37FC56A8CE68B6BFAEADF35F0BE10144F8A554FFC6B1EDAC6811)

1. 申请手机号码注册的验证码。
  - 在使用手机号码注册之前，需要先验证您的手机，确保该手机归您所有。
  - 当前认证服务暂不支持向中国大陆推送手机验证码/通知短信。如果您项目的“数据处理位置”设置为“中国”且需要向中国大陆推送手机验证码/通知消息，请通过您的云函数或服务器接收验证码并发送短信。详情可参考[启用手机号码](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-authentication-method-0000002383148278#section16830152153116)。
  调用
  Auth.requestVerifyCode
  申请验证码。
  ```
  import auth from '@hw-agconnect/auth';
  import { VerifyCodeAction } from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.requestVerifyCode({
    action: VerifyCodeAction.REGISTER_LOGIN,
    lang: 'zh_CN',
    sendInterval: 60,
    verifyCodeType: {
      phoneNumber: '138********',
      countryCode: '86',
      kind: 'phone',
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功
  
  }).catch((error: BusinessError) => {
    // 验证码申请失败
  
  })
  ```

1. 使用手机号码注册用户。
  调用[Auth.createUser](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-api-auth-0000002273777093#section19861514132515)注册用户。注册成功后，系统会自动登录，无需再次调用登录接口。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.createUser({
    kind: 'phone',
    countryCode: '86',
    phoneNumber: '138********',
    password: 'your password',// 可以给用户设置初始密码，后续可以用密码来登录
    verifyCode: 'xxxxxx'
  }).then(result => {
    // 创建用户成功
  }).catch((error: BusinessError) => {
    // 创建用户失败
  })
  ```

1. 登录成功后可以调用Auth.getCurrentUser获取用户账号数据。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser();
  ```

#### 密码登录

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/ThWz4m0HQGOIp7W5AG9yIQ/zh-cn_image_0000002748529459.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5120DEDFF567E65697487A8A2685CE5A5C95D2C28D3182BD46E6B06C1094740)

1. 在应用的登录界面，初始化Auth实例，获取HarmonyOS 开发者中心的用户信息，检查是否有已经登录的用户。如果有，则可以直接进入用户界面，否则显示登录界面。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then(user=>{
    if(user){
      //业务逻辑
    }
  });
  ```
2. 调用Auth.signIn实现登录。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signIn({
    credentialInfo: {
      kind: 'phone',
      phoneNumber: '138********',
      countryCode: '86',
      password: 'your password'
    }
  }).then(user => {
    // 登录成功
  }).catch((error: BusinessError) => {
    // 登录失败
  });
  ```

#### 验证码登录

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/Z0G3BpzgSIiKbx9N5Jzh_A/zh-cn_image_0000002748529461.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=D065C883BB0FCF0FA38F293B1696E60AE1AE42129C2F37273C56966E3F8F9DB0)

1. 在应用的登录界面，初始化Auth实例，获取HarmonyOS 开发者中心的用户信息，检查是否有已经登录的用户。如果有，则可以直接进入用户界面，否则显示登录界面。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then(user=>{
    if(user){
      // 业务逻辑
    }
  });
  ```

1. 调用Auth.requestVerifyCode申请手机登录验证码。
  当前认证服务暂不支持向中国大陆推送手机验证码/通知短信。如果您项目的“数据处理位置”设置为“中国”且需要向中国大陆推送手机验证码/通知消息，请通过您的云函数或服务器接收验证码并发送短信。详情可参考[启用手机号码](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-authentication-method-0000002383148278#section16830152153116)。
  ```
  import auth from '@hw-agconnect/auth';
  import { VerifyCodeAction } from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.requestVerifyCode({
    action: VerifyCodeAction.REGISTER_LOGIN,
    lang: 'zh_CN',
    sendInterval: 60,
    verifyCodeType: {
      phoneNumber: '138********',
      countryCode: '86',
      kind: 'phone'
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功
  }).catch((error: BusinessError) => {
    // 验证码申请失败
  });
  ```

1. 调用Auth.signIn实现登录。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signIn({
    credentialInfo: {
      kind: 'phone',
      phoneNumber: '138********',
      countryCode: '86',
      verifyCode: 'xxxxxx'
    }
  }).then(user => {
    // 登录成功
  }).catch((error: BusinessError) => {
    // 登录失败
  });
  ```

#### 修改手机号码

- 修改手机号码需要用户处于登录状态。
- 当前认证服务暂不支持向中国大陆推送手机验证码/通知短信。如果您项目的“数据处理位置”设置为“中国”且需要向中国大陆推送手机验证码/通知消息，请通过您的云函数或服务器接收验证码并发送短信。详情可参考[启用手机号码](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-authentication-method-0000002383148278#section16830152153116)。

1. 调用Auth.requestVerifyCode申请验证码。
  ```
  import auth from '@hw-agconnect/auth';
  import { VerifyCodeAction } from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.requestVerifyCode({
    action: VerifyCodeAction.REGISTER_LOGIN,
    lang: 'zh_CN',
    sendInterval: 60,
    verifyCodeType: {
      phoneNumber: '138********',
      countryCode: '86',
      kind: "phone"
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功
  }).catch((error: BusinessError) => {
    // 验证码申请失败
  });
  ```
2. 调用AuthUser.updatePhone修改手机号码。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then((user) => {
    if(user){
      user.updatePhone({
        countryCode: '86',
        phoneNumber: '138********',
        verifyCode: 'xxxxxx',
        lang: 'zh_CN'
      })
    }
  })
  ```

对于修改手机号码操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。

#### 修改密码

修改密码时需要用户处于登录状态。

调用

AuthUser.updatePassword

修改密码。

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.updatePassword({
      password: 'your password',
      providerType: 'phone'
    })
  }
})
```

对于修改手机密码操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。

#### 重置密码

- 重置密码时用户可以不登录。
- 当前认证服务暂不支持向中国大陆推送手机验证码/通知短信。如果您项目的“数据处理位置”设置为“中国”且需要向中国大陆推送手机验证码/通知消息，请通过您的云函数或服务器接收验证码并发送短信。详情可参考[启用手机号码](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-enable-authentication-method-0000002383148278#section16830152153116)。

1. 调用Auth.requestVerifyCode申请验证码。
  ```
  import auth from '@hw-agconnect/auth';
  import { VerifyCodeAction } from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.requestVerifyCode({
    action: VerifyCodeAction.RESET_PASSWORD,
    lang: 'zh_CN',
    sendInterval: 60,
    verifyCodeType: {
      phoneNumber: '138********',
      countryCode: '86',
      kind: 'phone'
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功
  }).catch((error: BusinessError) => {
    // 验证码申请失败
  });
  ```
2. 调用Auth.resetPassword重置密码。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.resetPassword({
    kind: 'phone',
    password: '123456',
    phoneNumber: '138********',
    countryCode: '86',
    verifyCode: 'xxxxxx'  })
  ```

#### 更多信息

- 您如果想让用户可以使用多个账号登录您的应用，可以将多个账号进行关联。
- 当用户不需要使用应用，或者需要切换其他账号登录认证，可以先执行登出。
- 当用户需要注销当前用户，可以进行销户。
- 对于销户、修改密码、关联账号以及重置手机账号和邮箱账号等敏感操作，为了提高安全性，需要用户必须在5分钟内登录过才能执行。如果用户执行敏感操作时登录超过5分钟，需要账号重认证后再执行敏感操作。
- 您可以参考异常处理实现自己的异常处理机制，从而减少异常情况的发生。
- 您可以使用云函数触发器来接收用户注册、登录、销户等关键事件，从而扩展认证服务的能力。
- 您可以参考管理用户对用户进行解锁、停用等操作。
