---
title: "悬浮窗接单抢单解决方案"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/driverfloatingwindow-0000002736192711
fileName: driverfloatingwindow-0000002736192711
lang: cn
section: "行业解决方案 > 行业分类 > 出行导航类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:08:14"
---
# 悬浮窗接单抢单解决方案

#### 场景介绍

在出行接单场景中，通过全局悬浮窗技术将高频的订单查看与抢单动作从主应用界面剥离，实时监听订单状态，在保障行车安全的前提下最大化接单效率。本示例基于[floatingBall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-floatingball)提供“全局跟随、即时触达、轻量交互”的抢单能力。

- 实时动态监控：悬浮窗常驻屏幕顶层，实时推送新订单距离、金额及乘客信息，确保司机在行驶或等待间隙也能第一时间掌握订单动态，避免错过高优订单。
- 一键快速响应：通过悬浮窗上的快捷按钮，司机无需切换至主应用界面即可完成抢单操作，大幅缩短反应时间，提升接单成功率。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/YjntyuloS_-IduyjP8IOcg/zh-cn_image_0000002804476017.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC9786EA3720796815788A07C7B99DF8C11D9DC238EF7675BF56EC82F6D2D74D)

#### 实现思路

1. 创建悬浮窗控制器：通过floatingBall.create()创建FloatingBallController，传入AbilityContext建立上下文关联。
  ```
  let config: floatingBall.FloatingBallConfiguration = {
    context: this.abilityContext
  };
  this.controller = await floatingBall.create(config);
  ```
2. 启动悬浮窗：配置悬浮窗的显示样式：标题、内容、背景色，调用startFloatingBall展示。
  ```
  let params: floatingBall.FloatingBallParams = {
    template: floatingBall.FloatingBallTemplate.EMPHATIC,
    title: this.getFloatBallTitle(orderCount),
    content: this.getFloatBallContent(),
    backgroundColor: Constants.FLOAT_BALL_BG_COLOR
  };
  
  await this.controller.startFloatingBall(params);
  ```
3. 注册点击事件：点击悬浮窗时，通过restoreMainWindow()拉起应用主窗口，同时通过Want参数传递targetPage: 'OrderPage'，告知应用需要跳转到接单页面。
  ```
  this.controller.on('click', () => {
    hilog.info(DOMAIN, Constants.TAG_FLOAT_BALL,'FloatBall clicked');
    let want: Want = {
      bundleName: Constants.BUNDLE_NAME,
      abilityName: Constants.ABILITY_NAME,
      parameters: {
        'targetPage': Constants.PAGE_ORDER
      }
    };
    if (this.controller) {
      this.controller.restoreMainWindow(want).then(() => {
        hilog.info(DOMAIN, Constants.TAG_FLOAT_BALL,'restoreMainWindow success');
      }).catch((err: Error) => {
        hilog.error(DOMAIN, Constants.TAG_FLOAT_BALL,'restoreMainWindow failed: %{public}s', err.message);
      });
    }
  });
  ```
  ```
  onNewWant(want: Want): void {
    hilog.info(DOMAIN, TAG, '%{public}s', 'Ability onNewWant');
    this.checkTargetPage(want);
  }
  
  private checkTargetPage(want: Want): void {
    if (want.parameters) {
      let targetPage = want.parameters.targetPage;
      hilog.info(DOMAIN, TAG, 'checkTargetPage: targetPage=%{public}s', JSON.stringify(targetPage));
      if (targetPage === 'OrderPage') {
        let navPathStack = AppStorage.get<NavPathStack>('navPathStack');
        if (navPathStack) {
          // Skip navigation if the stack top is already OrderPage to avoid duplicate pushes
          let pathNames = navPathStack.getAllPathName();
          if (pathNames.length > 0 && pathNames[pathNames.length - 1] === Constants.PAGE_ORDER) {
            hilog.info(DOMAIN, TAG, 'Already on OrderPage, skip navigation');
            return;
          }
          // App already loaded (warm start): navigate directly instead of relying on onPageShow
          // Fixes the issue that tapping the float ball does not navigate when the app is in the foreground
          navPathStack.pushPath({ name: Constants.PAGE_ORDER });
        } else {
          // Cold start: Index is not loaded yet, defer navigation to onPageShow
          AppStorage.setOrCreate(Constants.KEY_SHOULD_NAVIGATE_TO_ORDER, true);
        }
      }
    }
  }
  ```
4. 更新悬浮窗内容：当订单数量变化时，调用updateFloatingBall更新悬浮窗显示内容，无需重新创建。
  ```
  async updateFloatBall(orderCount: number): Promise<void> {
    if (!this.controller || !this.isRunning) {
      return;
    }
    try {
      let params: floatingBall.FloatingBallParams = {
        template: floatingBall.FloatingBallTemplate.EMPHATIC,
        title: this.getFloatBallTitle(orderCount),
        content: this.getFloatBallContent(),
        backgroundColor: Constants.FLOAT_BALL_BG_COLOR
      };
      await this.controller.updateFloatingBall(params);
    } catch (e) {
      hilog.error(DOMAIN, Constants.TAG_FLOAT_BALL,'updateFloatBall failed: %{public}s', JSON.stringify(e));
    }
  }
  ```

#### 环境准备

- 本示例基于API Version 24 Release版本进行开发与验证。
- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。

#### 权限说明

允许应用使用闪控球的能力：[ohos.permission.USE_FLOAT_BALL](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/restricted-permissions#ohospermissionuse_float_ball)。

#### 工程目录

```
├──entry/src/main/ets                     // 代码区
│  ├──common
│  │  └──Constants.ets                    // 全局常量
│  ├──entryability
│  │  └──EntryAbility.ets                 // 悬浮球启停
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets           // 备份扩展能力
│  ├──pages
│  │  └──Index.ets                        // 主页面、接单页
│  └──utils
│     └── FloatBallManager.ets            // 悬浮窗管理器
└──entry/src/main/resources               // 应用资源目录（zh_CN/en_US多语言）
```

#### 参考文档

[floatingBall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-floatingball)

#### 示例代码

[悬浮窗接单抢单解决方案示例代码](https://gitcode.com/scenario_samples/DriverFloatingWindow)
