---
title: "匿名账号"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-operations/agc-help-auth-login-anonymous-0000002271416145
fileName: agc-help-auth-login-anonymous-0000002271416145
lang: cn
section: "上架分发与运营 > 运营 > 运营应用 > 产品运营 > 认证服务 > 登录"
updated: "2026-10-09 13:46:17"
---
# 匿名账号

您可以在应用中集成匿名账号认证方式，让您的用户可以使用游客模式进行身份验证。

#### 前提条件

- 您需要在HarmonyOS 开发者中心开通认证服务。
- 您需要先在您的应用中集成SDK。

#### 开发步骤

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bd/v3/jZJBjTiKTpWCEys0LnqyAg/zh-cn_image_0000002748609843.png?HW-CC-KV=V1&HW-CC-Date=20261205T121353Z&HW-CC-Expire=31536000000&HW-CC-Sign=9BCF5621162282F153E6C0B14B07602E4DD3B81D16E05C654860B5E92E69CE74)

1. 在应用的登录界面，初始化Auth实例，获取HarmonyOS 开发者中心的用户信息，检查是否有已经登录的用户。如果有，则可以直接进入用户界面，否则显示登录界面。可通过AuthUser.isAnonymous判断是否是匿名登录用户。
  ```
  import auth from '@hw-agconnect/auth';
  
  auth.getCurrentUser().then(user=>{
    if(user){
      // 业务逻辑
    }
  });
  ```
2. 调用Auth.signInAnonymously进行匿名登录，返回匿名用户信息。
  ```
  import auth from '@hw-agconnect/auth';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  auth.signInAnonymously().then(user => {
    // 匿名登录成功
  }).catch((error: BusinessError) => {
    // 匿名登录失败
  });
  ```

#### 更多信息

- 您如果想让用户可以使用多个账号登录您的应用，可以将多个账号进行关联。
- 当用户不需要使用应用，或者需要切换其他账号登录认证，可以先执行登出。
- 当用户需要注销当前用户，可以进行销户。
- 对于销户、修改密码、关联账号以及重置手机账号和邮箱账号等敏感操作，为了提高安全性，需要用户必须在5分钟内登录过才能执行。如果用户执行敏感操作时登录超过5分钟，需要账号重认证后再执行敏感操作。
- 您可以参考异常处理实现自己的异常处理机制，从而减少异常情况的发生。
- 您可以使用云函数触发器来接收用户注册、登录、销户等关键事件，从而扩展认证服务的能力。
- 您可以参考管理用户对用户进行解锁、停用等操作。
