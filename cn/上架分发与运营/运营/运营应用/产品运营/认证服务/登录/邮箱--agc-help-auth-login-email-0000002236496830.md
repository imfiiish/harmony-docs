---
title: "邮箱"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-email-0000002236496830
fileName: agc-help-auth-login-email-0000002236496830
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 登录"
updated: "2026-10-09 13:46:10"
---
# 邮箱

您可以在应用中集成邮箱账号认证方式，您的用户可以使用“邮箱地址+密码”或者“邮箱地址+验证码”的方式来登录您的应用。

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 注册

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/sklLtXcNSz-MV_C6uol1PQ/zh-cn_image_0000002748609961.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=BD240C21715D2506CC7D87F587D8137AC315E21166149B721E7F0A1476245925)

1. 在使用邮箱注册之前，需要先验证您的邮箱，确保该邮箱账户归您所有。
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
      email: 'xxxx@xxx.com',
      kind: 'email'
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功  
  }).catch((error: BusinessError) => {
    // 验证码申请失败      
  });
  ```
2. 使用邮箱账号注册用户。
  调用
  Auth.createUser
  注册用户。注册成功后，系统会自动登录，无需再次调用登录接口。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.createUser({
    "kind": 'email',
    "email": 'xxxx@xxx.com',
    "password": 'your password',
    "verifyCode": 'xxxxxx'
  }).then(result => {
    // 创建账号成功后，默认已登录  
  }).catch((error: BusinessError) => {
  // 创建用户失败  })
  ```
3. 登录成功后可以调用Auth.getCurrentUser获取用户账号数据。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser();
  ```

#### 密码登录

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/C5EfcCNXSOecPxebFfdj6Q/zh-cn_image_0000002748529883.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=31759C38184AA93863699A3742FCFDBA4AAE303C45A3EBD9D69169457C81886E)

1. 在应用的登录界面，初始化Auth实例，获取HarmonyOS 开发者中心的用户信息，检查是否有已经登录的用户。如果有，则可以直接进入用户界面，否则显示登录界面。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then(user=>{
    if(user){
      // 业务逻辑
    }});
  ```

1. 调用Auth.signIn实现登录。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signIn({
    autoCreateUser: true,
    credentialInfo: {
      kind: 'email',
      password: 'your password',
      email: 'xxxx@xxx.com'
    }
  }).then(user => {
    // 登录成功
  }).catch((error: BusinessError) => {
    // 登录失败
  });
  ```

#### 验证码登录

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/W2rmC8SKR_OHRwlPoBL4MA/zh-cn_image_0000002719089978.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=5016A88D29C3C4A0FAA8C0C1BC90240BE7216E3A6F744D13E2B0AA29069C5C90)

1. 在应用的登录界面，初始化Auth实例，获取HarmonyOS 开发者中心的用户信息，检查是否有已经登录的用户。如果有，则可以直接进入用户界面，否则显示登录界面。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then(user=>{
    if(user){
      // 业务逻辑
    }
  });
  ```

1. 调用Auth.requestVerifyCode申请登录验证码。
  ```
  import auth from '@hw-agconnect/auth';
  import { VerifyCodeAction } from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.requestVerifyCode({
    action: VerifyCodeAction.REGISTER_LOGIN,
    lang: 'zh_CN',
    sendInterval: 60,
    verifyCodeType: {
      email: 'xxxx@xxx.com',
      kind: 'email'
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功  
  }).catch((error: BusinessError) => {
    // 验证码申请失败      
  });
  ```

1. 调用Auth.signIn实现登录。
  password参数可以不传，如果同时输入了密码和验证码，则会同时验证密码和验证码。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signIn({
    credentialInfo: {
      kind: 'email',
      password: 'your password',
      email: 'xxxx@xxx.com',
      verifyCode: 'xxxxxx'
    }
  }).then(user => {
    // 登录成功
  }).catch((error: BusinessError) => {
    // 登录失败
  });
  ```

#### 修改邮箱地址

修改邮箱地址时需要用户处于登录状态。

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
      email: 'xxxx@xxx.com',
      kind: 'email'
    }
  }).then(verifyCodeResult => {
    // 验证码申请成功  
  }).catch((error: BusinessError) => {
  // 验证码申请失败      
  });
  ```
2. 调用AuthUser.updateEmail修改邮箱地址。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then((user) => {
    if(user){
      user.updateEmail({
        email: 'xxxx@xxx.com',
        lang: 'zh_CN',
        verifyCode: 'xxxxxx'
      })
    }
  })
  ```

对于修改邮箱地址操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。

#### 修改邮箱密码

修改邮箱密码时需要用户处于登录状态。

调用

AuthUser.updatePassword

修改密码。

```
import auth from '@hw-agconnect/auth';

auth.getCurrentUser().then((user) => {
  if(user){
    user.updatePassword({
      password: 'your password',
      verifyCode: 'xxxxxx',      
      providerType: 'email'
    })
  }
})
```

对于修改邮箱密码操作，要求用户必须在5分钟内登录过应用才能执行。若登录已超时，请参见[账号重认证](https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-reauthenticate-0000002271416149)先完成重认证。

#### 重置密码

重置密码时用户可以不登录。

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
      email: 'xxx@xxx.com',
      kind: 'email',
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
    kind: 'email',
    password: 'your password',
    email: 'xxxx@xxx.com',
    verifyCode: 'xxxxxx'
  })
  ```

#### 更多信息

- 您如果想让用户可以使用多个账号登录您的应用，可以将多个账号进行关联。
- 当用户不需要使用应用，或者需要切换其他账号登录认证，可以先执行登出。
- 当用户需要注销当前用户，可以进行销户。
- 对于销户、修改密码、关联账号以及重置手机账号和邮箱账号等敏感操作，为了提高安全性，需要用户必须在5分钟内登录过才能执行。如果用户执行敏感操作时登录超过5分钟，需要账号重认证后再执行敏感操作。
- 您可以参考异常处理实现自己的异常处理机制，从而减少异常情况的发生。
- 您可以使用云函数触发器来接收用户注册、登录、销户等关键事件，从而扩展认证服务的能力。
- 您可以参考管理用户对用户进行解锁、停用等操作。
