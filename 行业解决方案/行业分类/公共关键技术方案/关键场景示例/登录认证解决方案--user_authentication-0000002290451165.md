---
title: "登录认证解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/user_authentication-0000002290451165
fileName: user_authentication-0000002290451165
lang: cn
section: "行业解决方案 > 行业分类 > 公共关键技术方案 > 关键场景示例"
updated: "2026-11-06 04:34:27"
---
# 登录认证解决方案

#### 场景介绍

该解决方案按真实产品的完整登录链路组织，将以下四种登录方式与关键登录机制串联成一套可运行的登录合集：

**登录方式**

- 账号密码登录：账号信息通过关系型数据库持久化，密码经AES对称加密存储；首次输入自动注册。
- 指纹登录：通过用户认证拉起系统指纹认证（ATL1）。
- 面部识别登录：拉起系统人脸认证（ATL2）。
- 锁屏密码登录：拉起系统锁屏密码认证（ATL2）。

**关键登录机制**

- 隐私协议拦截：首次启动弹窗确认《用户协议》与《隐私政策》，同意后才能使用，不同意退出应用；同意记录按协议版本持久化。
- 首次登录门槛：未完成过一次密码登录前，生物识别方式置灰锁定。
- 快捷登录管理：密码登录成功后弹窗引导开启快捷登录（只引导一次），已登录首页提供开关随时管理。
- 防暴力尝试：密码连续输错5次锁定登录按钮30秒（实时倒计时），登录按钮内置加载态与防连点。
- 账号绑定：生物识别作为对最近一次密码登录账号的快捷解锁，认证面板明确展示"将登录账号"。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/1itOJ-n3RdOIQUawbRwCUw/zh-cn_image_0000002809456075.png?HW-CC-KV=V1&HW-CC-Date=20261205T121500Z&HW-CC-Expire=31536000000&HW-CC-Sign=F309BCDEED680E1B2658B2459E53F60F564BAB56A3467C143CA67F9382A7F74D)

#### 实现思路

**状态模型与持久化初始化**

登录状态分三层管理：

- 会话态：@Provide('isLogin') / @Provide('loginUser')由MainPage提供、LoginPage消费，仅存活于当前登录会话，退出登录即清空。
- 持久态（PersistentStorage + @StorageLink）：hasLoggedIn（首登门槛）、lastLoginUser（生物识别绑定的最近账号）、biometricEnabled（快捷登录开关）、biometricPromptDone（引导弹窗只弹一次）、isPrivacyAgreed（协议同意版本号，协议更新时提升Constants.PRIVACY_VERSION即可触发重新确认）。
- 会话级AppStorage（不持久化）：pwdFailCount / pwdLockUntil（密码失败计数与锁定截止时间），重启应用自动清零。

关键时序：PersistentStorage.persistProp必须在windowStage.loadContent的回调内调用——该回调先于页面挂载执行，@StorageLink绑定时持久化数据已就绪。

```
PersistentStorage.persistProp('hasLoggedIn', false);
PersistentStorage.persistProp('lastLoginUser', '');
PersistentStorage.persistProp('biometricEnabled', false);
// isPrivacyAgreed persists the agreement version (Constants.PRIVACY_VERSION); '' means not agreed
PersistentStorage.persistProp('isPrivacyAgreed', '');
// The quick-login prompt is shown only once (re-enable via the home-view toggle)
PersistentStorage.persistProp('biometricPromptDone', false);
```

**首页即登录页**

应用无路由跳转：MainPage根据isLogin状态在登录页（LoginPage子组件）与已登录首页之间条件切换，登录成功只翻转状态、退出登录切回登录页，全程无页面栈操作。

```
build() {
  Stack() {
    if (this.isLogin) {
      this.homeContent();
    } else {
      LoginPage();
    }
  }
  .width(Constants.FULL_WIDTH)
  .height(Constants.FULL_HEIGHT)
  .onAppear(() => {
    // Show the privacy dialog after mount (the window may not be ready in aboutToAppear)
    if (this.isPrivacyAgreed !== Constants.PRIVACY_VERSION) {
      this.showPrivacyDialog();
    }
  });
}
```

**首次启动隐私协议拦截**

未同意当前版本协议前不可使用应用（合规要求）：MainPage在根节点挂载后（.onAppear，避免窗口未就绪导致弹窗不显示）弹出拦截弹窗，"同意并继续"记录协议版本、登录页协议勾选自动保持；"不同意并退出"调用terminateSelf()退出应用。

```
private showPrivacyDialog() {
  this.uiContext.showAlertDialog({
    title: $r('app.string.privacy_dialog_title'),
    message: $r('app.string.privacy_dialog_message'),
    autoCancel: false,
    primaryButton: {
      value: $r('app.string.privacy_dialog_disagree'),
      action: () => {
        (this.uiContext.getHostContext() as common.UIAbilityContext).terminateSelf();
      }
    },
    secondaryButton: {
      value: $r('app.string.privacy_dialog_agree'),
      action: () => {
        this.isPrivacyAgreed = Constants.PRIVACY_VERSION;
      }
    }
  });
}
```

**登录方式页内切换**

登录页内部通过状态变量loginMethod管理当前登录方式（password / fingerprint / face / pin），顶部标签切换后条件渲染对应的表单或认证面板，避免为每种方式单独建页，贴近实际登录场景。

```
build() {
  Column() {
    this.loginHeader();
    this.methodTabs();
    if (this.loginMethod === 'password') {
      this.userNameInput();
      this.passwordInput();
      this.setPrivacy();
      this.loginUnit();
    } else {
      this.biometricPanel();
      this.setPrivacy();
      this.biometricTrigger();
    }
  }
  .height(Constants.FULL_HEIGHT)
  .width(Constants.FULL_WIDTH)
  .backgroundColor(Constants.BACKGROUND_COLOR)
  .safeAreaPadding({
    top: this.uiContext.px2vp(this.topRectHeight),
    bottom: this.uiContext.px2vp(this.bottomRectHeight)
  });
}
```

**首次登录门槛与方式锁定**

生物识别方式必须同时满足两个条件才可使用：完成过一次密码登录（hasLoggedIn）且用户已开启快捷登录（biometricEnabled）。不满足时标签置灰，点击按原因分别提示"请先使用账号密码完成首次登录"或"暂未开启快捷登录"。

```
// Biometric methods are locked until the first password login is done and quick login is enabled
private isMethodLocked(tabMethod: string): boolean {
  return tabMethod !== 'password' && !(this.hasLoggedIn && this.biometricEnabled);
}

// Lock reason tip: not logged in yet vs quick login not enabled
private lockedTip(): ResourceStr {
  return this.hasLoggedIn ? $r('app.string.biometric_not_enabled_tip') : $r('app.string.first_login_tip');
}
```

快捷登录的开启遵循真实产品流程：首次密码登录成功后，MainPage通过@Watch('onLoginChange')监听isLogin翻转，弹窗引导开启（左"暂不"右"开启"，符合系统对话框规范）；引导只进行一次（biometricPromptDone持久化），此后用户在已登录首页的"快捷登录"开关卡片中随时开启或关闭。

**密码防暴力尝试与防连点**

登录按钮内置isLogging加载守卫（点击后转圈并禁用，防止异步落库期间重复提交）；密码比对失败时累计会话级失败计数pwdFailCount，连续达到5次将pwdLockUntil置为30秒后的时间戳并启动倒计时，按钮文案变为"N秒后重试"且禁用，到期自动恢复；登录成功则清空计数与锁定。

```
// Whether password login is in the lockout cooldown
private isLocked(): boolean {
  return Date.now() < this.pwdLockUntil;
}

// Lockout countdown: refresh remaining seconds every second; unlock automatically when it ends
private startLockTimer() {
  if (this.lockTimer >= 0) {
    clearInterval(this.lockTimer);
  }
  this.lockRemaining = Math.ceil((this.pwdLockUntil - Date.now()) / 1000);
  this.lockTimer = setInterval(() => {
    const remainMs: number = this.pwdLockUntil - Date.now();
    if (remainMs <= 0) {
      this.lockRemaining = 0;
      clearInterval(this.lockTimer);
      this.lockTimer = -1;
    } else {
      this.lockRemaining = Math.ceil(remainMs / 1000);
    }
  }, 1000);
}

// Login button text: loading / lockout countdown / default
private loginButtonText(): ResourceStr {
  if (this.isLocked()) {
    return $r('app.string.login_locked_button', this.lockRemaining);
  }
  return $r('app.string.login');
}
```

**生物识别快捷登录**

生物识别被视为对最近一次密码登录账号（lastLoginUser）的快捷解锁，而非独立登录方式。触发前依次校验：首登门槛与快捷登录开关→隐私协议版本→设备认证能力（UserAuth.isAuthAvailable），全部通过后才按当前方式拉起系统认证。

```
// Biometric login: check the first-login gate, quick-login toggle and privacy agreement before system auth
private biometricLogin() {
  if (!this.hasLoggedIn || !this.biometricEnabled) {
    this.uiContext.getPromptAction().showToast({
      message: this.lockedTip(),
      duration: Constants.TOAST_INTERVAL_TIME
    });
    return;
  }
  if (this.isPrivacyAgreed !== Constants.PRIVACY_VERSION) {
    this.uiContext.getPromptAction().showToast({
      message: $r('app.string.privacy_first')
    });
    return;
  }
  let context = this.uiContext.getHostContext() as common.Context;
  if (!this.methodAvailable()) {
    this.uiContext.getPromptAction().showToast({
      message: $r('app.string.auth_not_supported'),
      duration: Constants.TOAST_INTERVAL_TIME
    });
    return;
  }
  // ...
  if (this.loginMethod === 'face') {
    UserAuth.faceIdentification(onSuccess, onFail, context);
  } else if (this.loginMethod === 'pin') {
    UserAuth.pullUpLock(onSuccess, onFail, context);
  } else {
    UserAuth.fingerIdentification(onSuccess, onFail, context);
  }
}
```

认证成功后登录lastLoginUser（未绑定时回退为"本机用户"）；认证面板展示"将登录账号：%s"，明确快捷登录与账号的绑定关系。

**拉起系统用户认证**

三种生物识别方式统一通过userAuth.getUserAuthInstance拉起系统认证，按方式设置认证类型与信任等级（指纹ATL1/人脸ATL2/锁屏密码ATL2），认证结果通过on('result')回调处理：

```
// Start user auth; invoke onSuccess on success and onFail on failure
static async startUserAuth(authParam: userAuth.AuthParam, widgetParam: userAuth.WidgetParam,
  onSuccess: VoidCallback, onFail: (code: number) => void) {
  try {
    let userAuthInstance = userAuth.getUserAuthInstance(authParam, widgetParam);
    userAuthInstance.on('result', {
      onResult: (result: userAuth.UserAuthResult) => {
        if (result.result === userAuth.UserAuthResultCode.SUCCESS) {
          Logger.info('testTag', 'userAuthInstance result success');
          onSuccess();
        } else {
          Logger.info('testTag', `userAuthInstance result fail: ${result.result}`);
          onFail(result.result);
        }
      }
    });
    userAuthInstance.start();
  } catch (e) {
    const err = e as BusinessError;
    Logger.info('testTag', `pull up user auth fail: ${err.code} ${err.message}`);
    onFail(err.code);
  }
}
```

**账号密码登录**

用户信息通过关系型数据库（relationalStore）持久化，密码经@ohos/crypto-jsAES对称加密后存储。登录时按用户名查询记录：存在则解密比对密码，比对成功更新记录并登录；不存在则自动注册后登录。数据库文件位于应用沙箱，卸载应用即可清除。

**沉浸式适配**

全局开启沉浸式布局后，在EntryAbility中获取系统避让区域高度并写入AppStorage，各页面通过@StorageProp读取并统一避让，同时监听避让区域变化动态适配。

要保证设备已经启动锁屏密码/指纹识别/人脸识别的功能。录制截图时指纹、人脸、密码验证页为黑屏。

#### 环境准备

- 本示例基于DevEco Studio 26.0.0 Release版本进行编译运行。
- 本示例基于API Version 26 Release版本进行开发与验证。
- 本示例基于HarmonyOS 7.0.0 Release版本进行开发。

#### 权限说明

- 获取身份认证权限：ohos.permission.ACCESS_BIOMETRIC。
- 获取网络权限：ohos.permission.INTERNET。

#### 工程目录

```
├──entry/src/main/ets/                       // 代码区
│  ├──common
│  │  ├──AccountInfo.ets                     // 数据模型与表接口
│  │  └──Constants.ets                       // 常量文件（含协议版本、防暴力参数）
│  ├──database
│  │  ├──AccountTable.ets                    // 账户信息CRUD
│  │  └──Rdb.ets                             // 关系型数据库封装
│  ├──entryability
│  │  └──EntryAbility.ets                    // 应用入口（沉浸式+PersistentStorage初始化）
│  ├──pages
│  │  ├──MainPage.ets                        // 唯一入口页（登录态切换+隐私拦截+快捷登录开关）
│  │  └──LoginPage.ets                       // 登录页组件（方式切换+防暴力+快捷登录）
│  └──utils
│     ├──Logger.ets                          // 日志工具类
│     └──UserAuth.ets                        // 用户认证工具类
└──entry/src/main/resources                  // 应用资源目录
   ├──base/element                           // 字符串与颜色资源
   ├──base/profile                           // 页面配置
   └──rawfile                                // 用户协议与隐私政策HTML
```

#### 模块依赖

[@ohos/crypto-js](https://ohpm.openharmony.cn/#/cn/detail/@ohos%2Fcrypto-js)

#### 参考文档

- @ohos.userIAM.userAuth
- 通过关系型数据库实现数据持久化
- PersistentStorage：持久化存储UI状态

#### 示例代码

[登录认证解决方案示例代码](https://gitcode.com/scenario_samples/UserAuthDemo)
