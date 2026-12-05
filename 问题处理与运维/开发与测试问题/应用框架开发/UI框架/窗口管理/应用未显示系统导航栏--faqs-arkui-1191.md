---
title: "应用未显示系统导航栏"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1191
fileName: faqs-arkui-1191
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 窗口管理"
updated: "2026-10-27 10:01:28"
---
# 应用未显示系统导航栏

#### 问题现象

页面沉浸式全屏显示，不显示底部系统导航栏。

期望效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/VqF2AlErRq2Cu9ZAQVeUHw/zh-cn_image_0000002628752866.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E33C6F24BCD66DB38247912EBC68E81CF9508618C46CF0FE90F2E42D8AB8075)

实际效果：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/AytyJQ3kSAeXyM2GzjDCzQ/zh-cn_image_0000002658952185.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=97B3EC9D9E4BC80B604E4BAE53F64A1DFEC98E43414A37A2BCC191F3A1EFACE7)

#### 背景知识

- setSpecificSystemBarEnabled：在全屏主窗口下设置主窗口三键导航栏、状态栏、底部导航条的显示和隐藏。
- setWindowSystemBarEnable可设置主窗口状态栏、底部导航（根据用户设置，可表现为导航条或三键导航栏）的可见模式，状态栏和底部导航通过status控制、navigation参数无效果，使用Promise异步回调。

#### 问题定位

全局搜索关键字setSpecificSystemBarEnabled和setWindowSystemBarEnable，查看页面是否通过接口设置状态栏导航栏的具体显示/隐藏状态。

- 场景一：使用setSpecificSystemBarEnabled设置导航栏隐藏。
  ```
  aboutToAppear(): void {
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((lastWindow) => {
        lastWindow.setSpecificSystemBarEnabled('navigationIndicator', false); // 设置导航栏隐藏
      });
  }
  ```
- 场景二：使用setWindowSystemBarEnable设置导航栏隐藏。
  ```
  aboutToAppear(): void {
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((lastWindow) => {
        lastWindow.setWindowSystemBarEnable([]); // 设置导航栏隐藏
      });
  }
  ```

#### 分析结论

场景一：应用在不应该隐藏导航栏的界面，错误的使用setSpecificSystemBarEnabled方法对系统导航栏进行隐藏。

场景二：应用在不应该隐藏导航栏的界面，错误的使用setWindowSystemBarEnable方法对系统导航栏进行隐藏。

#### 修改建议

- 场景一：使用setSpecificSystemBarEnabled方法设置导航条显示。
  ```
  import { window } from '@kit.ArkUI';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct SituationOne {
    aboutToAppear(): void {
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((lastWindow) => {
        lastWindow.setSpecificSystemBarEnabled('navigationIndicator', true); // 设置导航栏显示
      })
        .catch((err: BusinessError) => {
          console.error('Failed to get last window:', err);
        });
    }
  
    build() {
      Column() {
        Text('Hello World')
          .width('100%')
          .height('100%')
          .fontSize(30)
          .textAlign(TextAlign.Center);
      }
      .width('100%')
      .height('100%')
      .padding({ top: 20 })
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/bA5cQvAtTMO9jwLj2srNng/zh-cn_image_0000002628592972.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=7B07CA6E3F0FDB7ED89744370313D13FB115471AFF2E404891DC9D9F2787C23F)
- 场景二：使用setSpecificSystemBarEnabled方法设置导航条显示。
  ```
  import { window } from '@kit.ArkUI';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct SituationTwo {
    aboutToAppear(): void {
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((lastWindow) => {
        lastWindow.setWindowSystemBarEnable(['status', 'navigation']); // 设置导航栏显示
      })
        .catch((err: BusinessError) => {
          console.error('Failed to get last window:', err);
        });
    }
  
    build() {
      Column() {
        Text('Hello World')
          .width('100%')
          .height('100%')
          .fontSize(30)
          .textAlign(TextAlign.Center);
      }
      .width('100%')
      .height('100%')
      .padding({ top: 20 })
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
    }
  }
  ```
  效果图如下：
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/hQoTIFcoT-m8XUxeS7G7cw/zh-cn_image_0000002658832227.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=F40408FC8F73DE2BACD91BF4EF9E2EA20E3C837BB3E2AFAB5BE37534DB9A9940)
