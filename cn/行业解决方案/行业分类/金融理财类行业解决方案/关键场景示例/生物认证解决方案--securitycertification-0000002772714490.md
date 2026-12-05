---
title: "生物认证解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/securitycertification-0000002772714490
fileName: securitycertification-0000002772714490
lang: cn
section: "行业解决方案 > 行业分类 > 金融理财类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:08:16"
---
# 生物认证解决方案

#### 场景介绍

生物认证能力在金融理财类应用中有着广泛需求。用户登录理财账户、确认支付或查看敏感资产信息时，无需手动输入密码，即可快速完成高可信等级的身份核验，有效防止账户被他人冒用。

本示例主要基于[User Authentication Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/user-authentication-kit)实现系统级人脸/指纹双模认证登录：先通过[获取认证能力](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/obtain-supported-authentication-capabilities)接口getAvailableStatus校验设备能力与ATL3可信等级，再使用安全随机数生成防重放挑战值challenge，随后通过[用户认证API](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth)的getUserAuthInstance拉起系统认证控件完成认证。

本示例适用于下述场景：

- 人脸识别：用户登录理财账户、查看持仓明细时，通过系统认证控件调用前置摄像头完成人脸比对，免密完成ATL3级核验；折叠状态切换引起的角度变化由系统自动适配，应用仅需保证自身页面布局正常。
- 指纹识别：用户在支付确认、转账等敏感操作前，通过系统认证控件调用指纹传感器完成身份核验，适用于已录入指纹的设备。
- 口令兜底：人脸/指纹连续失败达到阈值（3次）或被系统临时冻结时，通过on('authTip')感知认证中间状态，弹出口令兜底弹窗引导用户使用锁屏密码完成ATL3级验证，避免用户被锁在应用之外。
- 使用三方人脸识别SDK：若业务使用三方人脸识别SDK（自建相机预览流）替代系统认证控件，需重点关注屏幕方向问题：折叠屏展开/折叠时前置摄像头相对屏幕的安装角度随之变化，需参考相机旋转角度适配方案动态调整预览流方向，其活体检测能力与可信等级需业务自行评估。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/Lb3oKagZTiChfZ5BtuKiFg/zh-cn_image_0000002772895664.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=99D72A5DC7C3E4B3DCE057BD03665C584692BB8F91FD17091CFDB837BD063B11)

#### 实现思路

1. 认证前能力检测。
  不同设备对人脸、指纹的支持程度不一，发起认证前必须先通过getAvailableStatus校验设备是否支持对应认证类型且满足指定可信等级。本示例将以登录、支付为代表的高安全场景可信等级设为ATL3，只有达到该等级的生物认证结果才被接受。认证入口在面对不支持的类型时置灰并提示，从源头避免无效交互。
  请确认设备已录入对应人脸或指纹，并在支持生物识别的真机上运行，模拟器通常无法完成真实认证。
  ```
  // Check whether the device supports the given auth type at the given trust level
  export function isAuthAvailable(authType: userAuth.UserAuthType,
    trustLevel: userAuth.AuthTrustLevel = ATL3): boolean {
    try {
      userAuth.getAvailableStatus(authType, trustLevel);
      return true;
    } catch (error) {
      // ...
      return false;
    }
  }
  ```
2. 生成安全随机挑战值。
  User Authentication Kit要求使用[安全随机数生成器](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/crypto-generate-random-number)生成认证所需的安全随机挑战值challenge，用于防止重放攻击。
  ```
  // Generate a 16-byte secure random challenge to prevent replay attacks
  export function generateChallenge(): Uint8Array {
    try {
      const rand: cryptoFramework.Random = cryptoFramework.createRandom();
      const data: cryptoFramework.DataBlob = rand.generateRandomSync(16);
      // Copy into a standalone Uint8Array without byteOffset before passing to the kit
      return new Uint8Array(data.data);
    } catch (err) {
      // ...
      // Fallback to a fixed but valid 16-byte challenge
      return new Uint8Array(16).fill(0x5a);
    }
  }
  ```
3. 构建认证参数与系统认证控件参数。
  根据[用户认证](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth)要求，分别构建人脸与指纹的AuthParam及用于拉起系统认证控件的WidgetParam。WidgetParam的可选字段navigationButtonText在未提供时不应出现在对象中，否则会将undefined判为非法并抛出参数错误。
  ```
  // Build the face auth param with a fresh challenge at ATL3
  export function buildFaceAuthParam(): userAuth.AuthParam {
    return {
      challenge: generateChallenge(),
      authType: [userAuth.UserAuthType.FACE],
      authTrustLevel: userAuth.AuthTrustLevel.ATL3
    };
  }
  
  // Build the display param of the system auth control
  // navigationButtonText is optional and must be absent from the object when not provided
  export function buildWidgetParam(title: string, navigationButtonText?: string): userAuth.WidgetParam {
    const param: userAuth.WidgetParam = { title: title };
    if (navigationButtonText !== undefined && navigationButtonText.length > 0) {
      param.navigationButtonText = navigationButtonText;
    }
    return param;
  }
  ```
4. 通用认证流程封装。
  人脸与指纹共用一套认证流程：创建认证实例、订阅结果、启动认证。通过getUserAuthInstance创建实例后调用on('result')订阅认证结果，监听成功码后路由跳转，同时针对用户取消、认证失败、参数异常等分支分别处理并给出明确提示。
  ```
  // Common auth flow: create the instance, subscribe to tips and result, then start
  private startAuth(authParam: userAuth.AuthParam, title: string): void {
    if (this.authInProgress) {
      // ...
      return;
    }
    // Auth type requested at start; result.authType may be empty when auth fails
    const requestedAuthType: userAuth.UserAuthType = authParam.authType[0];
    try {
      const authSession: userAuth.UserAuthInstance = userAuth.getUserAuthInstance(authParam, buildWidgetParam(title));
      // Subscribe to auth tips before start to sense each compare failure and lockout
      authSession.on('authTip', (authTipInfo: userAuth.AuthTipInfo) => {
        this.handleAuthTip(authTipInfo, authSession);
      });
      authSession.on('result', {
        onResult: (result: userAuth.UserAuthResult) => {
          this.handleAuthResult(result, requestedAuthType, authSession);
        }
      });
      authSession.start();
      this.authInProgress = true;
    } catch (e) {
      const err: BusinessError = e as BusinessError;
      // ...
      this.showAuthError(err);
    }
  }
  ```
5. 感知认证中间状态与口令兜底。
  通过[感知和调整认证过程](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/perceive-adjust-authentication-process)提供的on('authTip')订阅认证中间状态，并按以下策略处理：
  - 收到比对失败提示（COMPARE_FAILURE）时累计失败次数，达到应用侧阈值3次（早于系统指纹连续失败5次的冻结上限）时主动cancel()结束认证；
  - 收到临时冻结（TEMPORARILY_LOCKED）/永久冻结（PERMANENTLY_LOCKED）提示时，说明系统已停止生物认证，直接置满计数并cancel()结束认证；
  - on('result')回调CANCELED且失败次数达到阈值时，弹出口令兜底弹窗，用户确认后拉起锁屏口令（PIN）认证，保持ATL3可信等级不降级；
  - fallbackPending标志位保证兜底弹窗展示期间，重复触达的认证结果/中间状态不会再次弹窗。
    ```
    // Handle intermediate auth tips: count each compare failure; end the session and switch
    // to the PIN fallback when the threshold is reached or biometrics are locked by the system
    private handleAuthTip(authTipInfo: userAuth.AuthTipInfo, authSession: userAuth.UserAuthInstance): void {
      if (!isBiometricType(authTipInfo.tipType)) {
        return;
      }
      if (authTipInfo.tipCode === userAuth.UserAuthTipCode.COMPARE_FAILURE) {
        this.authFailCount += 1;
        // ...
        if (this.authFailCount >= MAX_BIOMETRIC_AUTH_FAIL_COUNT) {
          // End the session proactively
          this.cancelAuthSession(authSession);
        }
        return;
      }
      if (authTipInfo.tipCode === userAuth.UserAuthTipCode.TEMPORARILY_LOCKED ||
        authTipInfo.tipCode === userAuth.UserAuthTipCode.PERMANENTLY_LOCKED) {
        // Biometric auth is locked by the system, switch to the PIN fallback directly
        // ...
        this.authFailCount = MAX_BIOMETRIC_AUTH_FAIL_COUNT;
        this.cancelAuthSession(authSession);
      }
    }
    ```
  handleAuthResult中触发口令兜底的分支：
  ```
  // Biometric auth ended with the fail threshold reached, guide the user to PIN fallback
  if (isBiometricType(requestedAuthType) && this.authFailCount >= MAX_BIOMETRIC_AUTH_FAIL_COUNT) {
    this.showBiometricFallback();
    return;
  }
  ```
6. 折叠屏状态感知与适配。
  需要说明的是，本示例的人脸/指纹认证通过系统认证控件完成，控件由系统进程渲染并调用系统相机，折叠状态切换引起的屏幕旋转角度（Display.rotation）与相机镜头安装角度变化由系统自动适配，WidgetParam也不提供角度与布局参数，因此系统认证本身不需要应用做单独的折叠屏角度适配，应用仅需适配自身页面在不同折叠状态下的布局与提示。
  若业务使用三方人脸识别SDK（自建相机预览流）替代系统认证控件，则需重点关注屏幕方向问题：折叠屏展开/折叠时设备自然方向改变，前置摄像头相对屏幕的安装角度随之变化，需参考[适配相机旋转角度](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation)监听display变化并实时修正预览旋转角度与布局宽高比，否则可能出现预览画面旋转、拉伸异常，导致人脸识别失败。

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 权限说明

使用生物识别权限：[ohos.permission.ACCESS_BIOMETRIC](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all#ohospermissionaccess_biometric)。

#### 工程目录

```
├──entry/src/main/ets                         // 代码区
│  ├──entryability
│  │  └──EntryAbility.ets                     // 应用入口，加载Login页面
│  ├──pages
│  │  ├──Login.ets                            // 登录页：人脸/指纹双认证入口
│  │  └──SecuredHome.ets                      // 认证成功后的安全首页
│  └──utils
│     ├──SecurityAuthManager.ets              // 认证能力检测、challenge生成、认证参数构建
│     └──FoldableManager.ets                  // 折叠屏状态检测与监听
└──entry/src/main/resources                   // 应用资源目录
```

#### 参考文档

[User Authentication Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/user-authentication-kit)

[@ohos.userIAM.userAuth (用户认证)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-useriam-userauth)

[如何通过指纹登录](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-user-authentication-1)

[相机会话旋转角度适配](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/camera-rotation-angle-adaptation)

#### 示例代码

[生物认证解决方案示例代码](https://gitcode.com/scenario_samples/SecurityCertification)
