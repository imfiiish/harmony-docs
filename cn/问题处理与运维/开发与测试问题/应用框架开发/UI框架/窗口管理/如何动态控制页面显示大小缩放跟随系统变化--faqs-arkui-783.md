---
title: "如何动态控制页面显示大小缩放跟随系统变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-783
fileName: faqs-arkui-783
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:20"
---
# 如何动态控制页面显示大小缩放跟随系统变化

#### 问题现象

如何动态控制页面显示大小缩放跟随系统变化，即在系统设置屏幕分辨率变化时，若页面已打开则不跟随系统变化；若页面未打开，则下次打开时跟随系统变化。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/c8wBQRmbTdO5zEVsgQwD4g/zh-cn_image_0000002628557634.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B91FCE159E3290351A0E5EC94F0F63CD7A584AEC78C9D467469636E7A816E54)

#### 背景知识

- WindowStage中提供的setDefaultDensityEnabled方法用于设置应用显示大小缩放是否跟随系统变化。不调用此接口进行设置，则表示不使用系统默认Density，即应用显示大小缩放将不会跟随系统的变化而自动调整。
- AppStorage：是HarmonyOS应用全局状态管理的核心工具，通过装饰器实现与UI组件的灵活同步，适用于跨组件、跨UIAbility的共享状态场景。

#### 解决方案

在EntryAbility中全局存储WindowStage对象，以便在整个应用中共享。在需要设置的页面中，通过页面的生命周期方法管理状态，并在页面显示时设置系统分辨率不跟随系统变化。具体实现如下：

1. 在EntryAbility里的onWindowStageCreate方法中使用AppStorage全局存储WindowStage对象，实现应用级全局状态共享。
  ```
  import { ConfigurationConstant, UIAbility } from '@kit.AbilityKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { window } from '@kit.ArkUI';
  
  const DOMAIN = 0x0000;
  
  export default class EntryAbility extends UIAbility {
    onCreate(): void {
      try {
        this.context.getApplicationContext().setColorMode(ConfigurationConstant.ColorMode.COLOR_MODE_NOT_SET);
      } catch (err) {
        hilog.error(DOMAIN, 'testTag', 'Failed to set colorMode. Cause: %{public}s', JSON.stringify(err));
      }
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onCreate');
    }
  
    onDestroy(): void {
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onDestroy');
    }
  
    onWindowStageCreate(windowStage: window.WindowStage): void {
      AppStorage.setOrCreate('windowStage', windowStage);
      // Main window is created, set main page for this ability
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
  
      windowStage.loadContent('pages/Index', (err) => {
        if (err.code) {
          hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
          return;
        }
        hilog.info(DOMAIN, 'testTag', 'Succeeded in loading the content.');
      });
    }
  
    onWindowStageDestroy(): void {
      // Main window is destroyed, release UI related resources
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageDestroy');
    }
  
    onForeground(): void {
      // Ability has brought to foreground
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onForeground');
    }
  
    onBackground(): void {
      // Ability has back to background
      hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onBackground');
    }
  };
  ```
2. 接着在需要设置的页面里通过onPageHide与onPageShow监听页面的显示与隐藏，从而将setDefaultDensityEnabled设置为true，使系统分辨率不跟随系统变化。
  ```
  import { window } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct SetDefaultDensity {
    @State isShow: boolean = false;
  
    onPageShow(): void {
      if (this.isShow) {
        (AppStorage.get('windowStage') as window.WindowStage).setDefaultDensityEnabled(true);
      }
    }
  
    onPageHide(): void {
      this.isShow = true;
    }
  
    build() {
      Column() {
        Text(this.isShow ? '不跟随系统分辨率变化' : '跟随系统分辨率变化');
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
