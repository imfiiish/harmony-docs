---
title: "进入页面后，页面自动滑动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-529
fileName: faqs-arkui-529
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:20:26"
---
# 进入页面后，页面自动滑动

#### 问题现象

应用跳转到新的页面时，页面开始移动（页面没受到触碰）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/kJYA9-X_TzmYTUB5oS2bsA/zh-cn_image_0000002628551062.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=B016EFE62BF1798AFD6ABF6AC3C6DE0AF688C20A9675019011DCDD8502B5EAFF)

#### 背景知识

- Scroll为可滚动的容器组件，当子组件的布局尺寸超过父组件的尺寸时，内容可以滚动。
- 设置fling属性时，滚动类组件根据传入的初始速度进行惯性滚动。

#### 问题定位

1. 使用DevEco Testing查看问题组件，该组件为Scroll组件。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/hGr8r4ttQSCbryTmqxJ3ig/zh-cn_image_0000002658910379.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=3AAA47D29A023F548DB557D960831046578FA08E8514AEC7E08BC5E3997A4E4D)
2. 查看该组件的设置，该组件设置了fling属性，且值不为0，进入页面时会有向下滚动的初速度。
  ```
  Scroll(this.scroller) {
    // 列表组件
  }
  .onAppear(() => {
    setTimeout(() => {
      this.scroller.fling(-100); // 设置了fling属性，且值不为0
    }, 500);
  })
  ```

#### 分析结论

Scroll组件设置了fling属性，且值不为0，进入页面时会有向下滚动的初速度，导致跳转到新页面时会自动滑动。

#### 修改建议

Scroll组件不设置fling属性。

```
@Entry
@Component
struct Index {
  pageInfos: NavPathStack = new NavPathStack();

  build() {
    Navigation(this.pageInfos) {
      Stack() {
        Button('点击跳转')
          .backgroundColor('#0A59F7')
          .fontColor(Color.White)
          .borderRadius('50%')
          .width(130)
          .height(50)
          .onClick(() => {
            this.pageInfos.pushPath({ name: 'Scroll' }); // 跳转到新页面
          });
      }
      .height('100%')
      .width('100%');
    }
    .hideTitleBar(true)
    .height('100%')
    .width('100%')
    .mode(NavigationMode.Stack);
  }
}
```

跳转后的页面src/main/ets/pages/ScrollPage.ets：

```
import { common } from '@kit.AbilityKit';
import { window } from '@kit.ArkUI';

@Builder
export function ScrollPageBuilder() {
  ScrollPage();
}

@Entry
@Component
struct ScrollPage {
  pageInfos: NavPathStack = new NavPathStack();
  private scroller = new Scroller();
  @State arr: number[] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

  build() {
    NavDestination() {
      Scroll(this.scroller) {
        Column({ space: 10 }) {
          ForEach(this.arr, (item: number) => {
            Text(item.toString())
              .width('90%')
              .height(150)
              .backgroundColor('#f1f3f5')
              .borderRadius(15)
              .fontSize(16)
              .textAlign(TextAlign.Center);
          });
        }
        .width('100%');
      }
      // 不设置fling属性
      .scrollBar(BarState.Off)
      .friction(0.1)
    }
    .onBackPressed(() => {
      this.pageInfos.pop(); // 弹出路由栈栈顶元素
      return true;
    })
    .onReady((navContext: NavDestinationContext) => {
      this.pageInfos = navContext.pathStack;
      let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
      window.getLastWindow(context).then((lastWindow) => {
        lastWindow.setWindowLayoutFullScreen(true);
      });
    })
    .hideTitleBar(true)
    .height('100%')
    .width('100%')
    .padding({ top: '123px' })
    .expandSafeArea([SafeAreaType.SYSTEM], [SafeAreaEdge.TOP, SafeAreaEdge.BOTTOM]);
  }
}
```

src/main/resources/base/profile/router_map.json：

```
{
  "routerMap": [
    {
      "name": "Scroll",
      "pageSourceFile": "src/main/ets/pages/ScrollPage.ets",
      "buildFunction": "ScrollPageBuilder"
    }
  ]
}
```

src/main/module.json5文件中需添加"routerMap": "$profile:router_map"。

效果图如下：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/CBny6El4SDetGPiaRAlxOw/zh-cn_image_0000002628391174.png?HW-CC-KV=V1&HW-CC-Date=20261205T121425Z&HW-CC-Expire=31536000000&HW-CC-Sign=9142EB44C0EF603E58C50325A4084EA0A43A5A036CF4975FC806D7F68DEADD50)
