---
title: "图片缩放后翻转180度"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-864
fileName: faqs-arkui-864
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:27"
---
# 图片缩放后翻转180度

#### 问题现象

对图片进行缩放，缩放过程中图片翻转180度。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/DtGLck5SQomoEMUi0erlGQ/zh-cn_image_0000002658918111.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=533598271A3BD312463F62B58B3B57825D87C760B163C1A2AFC171201F1F80F6)

#### 背景知识

- 通过scale可设置组件缩放。可以分别设置X轴、Y轴、Z轴的缩放比例，默认值为1，值小于0时倒转。
- PinchGesture用于触发捏合手势，触发捏合手势的最少手指为2指，最大为5指，最小识别距离为5vp。

#### 问题定位

1. 使用DevEco Testing查看问题组件，问题组件为Image组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/40dvELUORme4w4Jy0A5idw/zh-cn_image_0000002628398896.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4953710362074B155D44B397AC7A2CAC5522154369254AF148F2C56FC1C95FB)
2. 查看该问题组件的设置，该组件使用PinchGesture和scale进行图片缩放，且未对缩放的值进行限定，缩放时scale中的参数值小于0。
  ```
  @Component
  export struct Dialog {
    pageInfos: NavPathStack = new NavPathStack();
    @State offsetX: number = 1;
    @State offsetY: number = 1;
    private lastX: number = 0;
    private lastY: number = 0;
  
    build() {
      NavDestination() {
        Stack() {
          Image($r('app.media.product003')) // $r('app.media.product003')需要替换为开发者需要的图片资源文件
            .width('80%')
            .objectFit(ImageFit.Contain)
            .backgroundColor(Color.White)
            .scale({ x: this.offsetX, y: this.offsetY });
        }
        .height('100%')
        .width('100%')
        .gesture(
          PinchGesture({ fingers: 2 })
            .onActionUpdate((event: GestureEvent) => {
              console.info('event.scale', event.scale);
              this.offsetX = this.lastX + (event.scale - 1) * 3;
              this.offsetY = this.lastY + (event.scale - 1) * 3;
              // 未对缩放的值进行限定，缩放时scale中的参数值可能会小于0
            })
            .onActionEnd(() => {
              // 保存缩放倍数
              this.lastX = this.offsetX;
              this.lastY = this.offsetY;
            })
        )
      }
    }
  }
  ```

#### 分析结论

未对scale缩放的值进行限定，图片缩放后参数为负数，导致图片翻转180度。

#### 修改建议

合理限定scale参数的值的范围，防止出现负数造成图片翻转180度。

关键部分：

```
PinchGesture({ fingers: 2 })
  .onActionUpdate((event: GestureEvent) => {
    console.info('event.scale', event.scale);
    this.offsetX = this.lastX + (event.scale - 1) * 3;
    this.offsetY = this.lastY + (event.scale - 1) * 3;
    // 对缩放的值进行限定，保证缩放时scale中的参数值不会小于0
    if (this.offsetY < 0.7) {
      this.offsetY = 0.7;
    }
    if (this.offsetX < 0.7) {
      this.offsetX = 0.7;
    }
  })
```

完整示例：

```
import { window } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';

@Entry
@Component
struct NavigationDialog {
  pageInfos: NavPathStack = new NavPathStack();

  aboutToAppear() {
    this.pageInfos.pushPath({ name: 'PageMain' }, false);
  }

  build() {
    Stack() {
      Navigation(this.pageInfos)
        .hideNavBar(true)
        .width('100%')
        .height('100%');
    }
    .width('100%')
    .height('100%')
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
  }
}

@Builder
export function PageMainBuilder() {
  PageMain();
}

@Builder
export function DialogBuilder() {
  Dialog();
}

// 通过弹窗全屏显示图片
@Component
export struct Dialog {
  pageInfos: NavPathStack = new NavPathStack();
  @State offsetX: number = 1;
  @State offsetY: number = 1;
  private lastX: number = 0;
  private lastY: number = 0;

  aboutToAppear(): void {
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setWindowLayoutFullScreen(true);
      let systemBarProperties: window.SystemBarProperties = {
        statusBarColor: '#00000000',
        statusBarContentColor: '#ffffff'
      };
      lastWindow.setWindowSystemBarProperties(systemBarProperties);
    });
  }

  aboutToDisappear(): void {
    let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    window.getLastWindow(context).then((lastWindow) => {
      lastWindow.setWindowLayoutFullScreen(false);
      let systemBarProperties: window.SystemBarProperties = {
        statusBarColor: '#00000000',
        statusBarContentColor: '#000000'
      };
      lastWindow.setWindowSystemBarProperties(systemBarProperties);
    });
  }

  build() {
    NavDestination() {
      Stack() {
        Image($r('app.media.beauty')) // $r('app.media.beauty')需要替换为开发者需要的图片资源文件
          .width('80%')
          .objectFit(ImageFit.Contain)
          .backgroundColor(Color.White)
          .scale({ x: this.offsetX, y: this.offsetY }); // 缩放图片
      }
      .height('100%')
      .width('100%')
      .gesture(
        PinchGesture({ fingers: 2 })
          .onActionUpdate((event: GestureEvent) => {
            console.info('event.scale', event.scale);
            this.offsetX = this.lastX + (event.scale - 1) * 3;
            this.offsetY = this.lastY + (event.scale - 1) * 3;
            // 对缩放的值进行限定，保证缩放时scale中的参数值不会小于0
            if (this.offsetY < 0.7) {
              this.offsetY = 0.7;
            }
            if (this.offsetX < 0.7) {
              this.offsetX = 0.7;
            }
          })
          .onActionEnd(() => {
            // 保存缩放倍数
            this.lastX = this.offsetX;
            this.lastY = this.offsetY;
          })
      )
      .onClick(() => {
        this.pageInfos.pop();
      })
      .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
    }
    .hideTitleBar(true)
    .systemTransition(NavigationSystemTransitionType.NONE)
    .onReady((context: NavDestinationContext) => {
      this.pageInfos = context.pathStack;
    })
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Black)
    .mode(NavDestinationMode.DIALOG)
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
  }
}

@Component
export struct PageMain {
  pageInfos: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Stack() {
        Image($r('app.media.beauty')) // $r('app.media.beauty')需要替换为开发者需要的图片资源文件
          .width(200)
          .height(200)
          .objectFit(ImageFit.Contain)
          .onClick(() => {
            this.pageInfos.pushPath({ name: 'Dialog' });
          });
      }
      .width('100%')
      .height('100%');
    }
    .hideTitleBar(true)
    .onReady((context: NavDestinationContext) => {
      this.pageInfos = context.pathStack;
    })
    .height('100%')
    .width('100%')
    .mode(NavDestinationMode.STANDARD);
  }
}
```

src/main/resources/base/profile/router_map.json:

```
{
  "routerMap": [
    {
      "name": "PageMain",
      "pageSourceFile": "src/main/ets/pages/Index.ets",
      "buildFunction": "PageMainBuilder"
    },
    {
      "name": "Dialog",
      "pageSourceFile": "src/main/ets/pages/Index.ets",
      "buildFunction": "DialogBuilder"
    }
  ]
}
```

src/main/module.json5中添加配置："routerMap": "$profile:router_map"。

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/S2afJIXNTYG4Uo7TNIlQrw/zh-cn_image_0000002658798171.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=93EC15A730D276B40C86AC257BC8686811CAE64B798E383637BF2CD45C78D3A9)
