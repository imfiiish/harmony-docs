---
title: "自有账号"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-self-0000002271496193
fileName: agc-help-auth-login-self-0000002271496193
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 登录"
updated: "2026-10-09 13:46:15"
---
# 自有账号

如果您已经自行构建了认证系统，您可以通过自有账号来对接认证服务，让您的用户可以使用自有账号进行HarmonyOS 开发者中心身份验证。

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/Jt3CYmI8SlOTj9XprbZuOg/zh-cn_image_0000002748609227.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=0863E9F71A5F7DEFEEE3FA66CE5C46EF38DE846AF17FB4A3DE0E81FE1B328687)

1. 自有账号登录，并获取自有账号的用户授权信息。
  当用户登录开发者的服务器后，将其登录信息（例如用户名、头像信息等）发送给开发者自己的身份验证服务器，身份验证服务器对用户的身份进行验证，验证通过后，用于身份验证的服务器会产生一个自定义的令牌（例如Json Web Token），开发者将此令牌传递给HarmonyOS 开发者中心。
2. 使用从自有账号获取的JWT信息生成credentialInfo，并调用Auth.signIn实现登录。
  ```
  import auth from '@hw-agconnect/auth';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signIn({
    'credentialInfo': {
      kind: 'selfBuild',
      accessToken: 'JWT Token'
    }
  }).then(signInResult => {
      hilog.info(0x0000, 'testTag', '%{public}s',  `signInselfBuild success. result: ${signInResult.getUser().getUid()}`);
    })
    .catch((error: BusinessError) => {
      hilog.error(0x0000, 'testTag', '%{public}s', `signInselfBuild error, Code: ${error.code}, message: ${error.message}`);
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
