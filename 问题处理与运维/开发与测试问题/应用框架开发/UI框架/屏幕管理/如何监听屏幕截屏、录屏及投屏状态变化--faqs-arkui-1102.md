---
title: "如何监听屏幕截屏、录屏及投屏状态变化"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1102
fileName: faqs-arkui-1102
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 屏幕管理"
updated: "2026-10-27 10:01:14"
---
# 如何监听屏幕截屏、录屏及投屏状态变化

#### 问题现象

当用户处理隐私敏感数据时（如支付验证、身份信息录入），需主动监听用户的截屏、录屏及投屏行为。一旦检测到此类操作，应立即触发防护机制包括实时提醒用户风险或强制终止可能造成数据泄露的操作。

#### 背景知识

- on('screenshot')：开启截屏事件的监听。
- AppStorage：AppStorage是与应用进程绑定的全局UI状态存储中心，由UI框架在应用启动时创建，将UI状态数据存储于运行内存，实现应用级全局状态共享。
- display.on('captureStatusChange')：开启设备的屏幕显示信息是否被获取的监听。
- display.isCaptured：检查设备的屏幕显示信息是否被获取。
- showToast：创建并显示即时反馈。
- setWindowPrivacyMode：设置窗口是否为隐私模式，使用callback异步回调。设置为隐私模式的窗口，窗口内容将无法被截屏或录屏。
- window.getLastWindow：获取当前应用内层级最高的子窗口，使用callback异步回调。

#### 解决方案

- 方案一：通过display.on('captureStatusChange')监听设备的屏幕显示信息是否被获取，并在监听回调内给用户提示，具体实现如下：
  ```
  import { display } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct Index {
    aboutToAppear(): void {
  
      let callback: Callback<boolean> = (captureStatus: boolean) => {
        console.info('Listening capture status: ' + captureStatus);
        if (captureStatus) {
          this.getUIContext().getPromptAction().showToast({
            message: '您在尝试截屏、录屏，请注意保护隐私。',
            duration: 2000
          });
        }
      };
      // 开启设备的屏幕显示信息是否被获取的监听。
      display.on('captureStatusChange', callback);
    }
  
    build() {
      RelativeContainer() {
        Text('通过display.on(\'captureStatusChange\')监听屏幕状态')
          .padding({ left: 20, right: 20 })
          .alignRules({
            center: { anchor: '__container__', align: VerticalAlign.Center },
            middle: { anchor: '__container__', align: HorizontalAlign.Center }
          });
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  效果如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/9EMjrq8iSD6DXV1AaF4Cxw/zh-cn_image_0000002698150521.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=930004A04388EC10C94567AC0DEB2CC0C3DE3CB8BF89B9427B9FBD8A4B60D573)
- 方案二：通过display.isCaptured方法主动获取屏幕状态，具体实现如下：
  ```
  import { display } from '@kit.ArkUI';
  
  @Entry
  @Component
  struct CaptureThree {
    build() {
      RelativeContainer() {
        Button('通过display.isCaptured主动获取屏幕状态')
          .backgroundColor('#0A59F7')
          .alignRules({
            center: { anchor: '__container__', align: VerticalAlign.Center },
            middle: { anchor: '__container__', align: HorizontalAlign.Center }
          })
          .onClick(() => {
            // 通过display.isCaptured主动获取当前屏幕状态。
            if (display.isCaptured()) {
              this.getUIContext().getPromptAction().showToast({
                message: '您在尝试截屏、录屏、投屏，请注意保护隐私。',
                duration: 2000
              });
            } else {
              this.getUIContext().getPromptAction().showToast({
                message: '屏幕未进行截屏、录屏、投屏行为。',
                duration: 2000
              });
            }
          });
      }
      .height('100%')
      .width('100%');
    }
  }
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/2L48DrVwRmKaMDQIhzo5-A/zh-cn_image_0000002698150609.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A5FBE36B8CA625DF4F6BEC0ECCF3D6701E0CD5667C2F52600A553146C8B0AC1)
- 方案三：在代码中同时添加window.on('screenshot')和录屏display.on('captureStatusChange')的监听，观察到截屏事件的执行总是发生在录屏事件之前，事件的触发顺序提供了一种方式来区分应用程序中的截屏与录屏动作。
  1. 在EntryAbility中通过window.on('screenshot')监听用户的截屏操作，并保存在AppStorage中，具体实现如下：
    ```
    import { UIAbility } from '@kit.AbilityKit';
    import { hilog } from '@kit.PerformanceAnalysisKit';
    import { window } from '@kit.ArkUI';
    
    const DOMAIN = 0x0000;
    
    export default class EntryAbility extends UIAbility {
      onDestroy(): void {
        hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onDestroy');
      }
    
      onWindowStageCreate(windowStage: window.WindowStage): void {
        // Main window is created, set main page for this ability
        hilog.info(DOMAIN, 'testTag', '%{public}s', 'Ability onWindowStageCreate');
    
        windowStage.loadContent('pages/Page', (err) => {
          if (err.code) {
            hilog.error(DOMAIN, 'testTag', 'Failed to load the content. Cause: %{public}s', JSON.stringify(err));
            return;
          }
          AppStorage.setOrCreate('Status', 0);
          let windowClass = windowStage.getMainWindowSync();
          windowClass.on('screenshot', () => {
            // 保存截屏回调状态，走回调时为1，不走为0
            AppStorage.setOrCreate('Status', 1);
          });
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
  2. 在Page.ets中通过display.on('captureStatusChange')监听配合EntryAbility中保存的截屏状态来区分是截屏还是录屏和投屏，具体实现如下：
    ```
    import { display } from '@kit.ArkUI';
    
    @Entry
    @Component
    struct Page {
      aboutToAppear(): void {
        let callback: Callback<boolean> = (captureStatus: boolean) => {
          // 获取Status的值判断是不是截屏：0不是截屏，1是截屏
          let status = AppStorage.get('Status')!;
          if (status == 0) {
            if (captureStatus) {
              this.getUIContext().getPromptAction().showToast({
                message: '您在尝试投屏、录屏，请注意保护隐私。',
                duration: 2000
              });
            } else {
              this.getUIContext().getPromptAction().showToast({
                message: '投屏、录屏，已结束。',
                duration: 2000
              });
            }
          } else {
            this.getUIContext().getPromptAction().showToast({
              message: '您在尝试截屏，请注意保护隐私。',
              duration: 2000
            });
          }
          AppStorage.setOrCreate('Status', 0);
        };
        display.on('captureStatusChange', callback);
      }
    
      build() {
        RelativeContainer() {
          Text('截屏、投屏、录屏监听')
            .fontSize(15)
            .fontWeight(FontWeight.Bold)
            .alignRules({
              center: { anchor: '__container__', align: VerticalAlign.Center },
              middle: { anchor: '__container__', align: HorizontalAlign.Center }
            });
        }
        .height('100%')
        .width('100%');
      }
    }
    ```
    效果如下：
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/kh8hkA2yQpKM__MKZbr2Fg/zh-cn_image_0000002698230865.png?HW-CC-KV=V1&HW-CC-Date=20261205T121424Z&HW-CC-Expire=31536000000&HW-CC-Sign=97DE73218BD4E7AE0314C7C1CDBD22690CDBF595E43FAA5545409E341C98115F)

#### 常见FAQ

Q：为什么DevEco Testing工具的投屏，会不断触发window.on('screenshot')监听？

A：DevEco Testing投屏功能需持续捕获设备屏幕画面，其底层实现依赖系统截屏API。当投屏刷新率较高时，会频繁触发系统截屏事件，导致on('screenshot')监听被多次调用。

Q：应用监听用户截屏和录屏行为是否符合应用审核规范？

A：应用不得含有试图滥用或不当使用任何网络、设备以及干扰其他应用的安全隐患。具体审核要求请参考[应用审核指南](https://developer.huawei.com/consumer/cn/doc/doccenter-submission/50104)。
