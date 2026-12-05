---
title: "如何实现Tabs自定义页签的下划线与文字内容宽度一致"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-1278
fileName: faqs-arkui-1278
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > UI界面"
updated: "2026-10-27 03:21:05"
---
# 如何实现Tabs自定义页签的下划线与文字内容宽度一致

#### 问题现象

存在多个自定义页签，且每个页签下方都有下划线，如何控制页签的下划线与其文字内容的宽度保持一致？

页签文字短：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/10OEPrzPR7ehfz6JyfNvOA/zh-cn_image_0000002658957167.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=873D6E62BF574C7DE30EE0C6BCFD6EE3CB7C0E2D524B7585C31E9A091048BC33)

页签文字长：

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/4bVz11NTQbukteOpD4_7nQ/zh-cn_image_0000002658837237.png?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A247DEF03C68FF2A87C1CD3DEECC1866A8CFC6720DC99E7B17EEAFCAB57B18D)

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2c/v3/zNhUC4clSXuLqZ1sBmBekg/zh-cn_image_0000002628597972.gif?HW-CC-KV=V1&HW-CC-Date=20261205T121428Z&HW-CC-Expire=31536000000&HW-CC-Sign=B5D98FE5A1DA1650B110639241E4388F10F5389A6326B8BCB122834913664D3D)

#### 背景知识

- Tabs是通过页签进行内容视图切换的容器组件，每个页签对应一个内容视图。不支持自定义组件作为子组件，仅可包含子组件TabContent。
- onAreaChange在组件区域变化时触发该回调。仅会响应由布局变化所导致的组件大小、位置发生变化时的回调。

#### 解决方案

1. 通过点击事件，标记当前焦点所在的页面。
  ```
  ListItem() {
    Column() {
      Text((item == 2) ? '页签222222' : ('页签' + item))
        .fontWeight(index === this.focusIndex ? FontWeight.Bold : FontWeight.Normal)
        .onAreaChange((newValue: Area) => {
          if (index === this.focusIndex) {
            this.sizeValue = newValue.width;
          }
        });
  
      if (index === this.focusIndex) {
        Column().width(this.sizeValue).height(2).backgroundColor(Color.Gray);
      }
    };
  }
  .borderRadius(10).backgroundColor(0xFFFFFF)
  .height(50)
  .onClick(() => {
    this.controller.changeIndex(index);
    this.focusIndex = index;
    this.scrollerForList.scrollToIndex(index, true, ScrollAlign.CENTER);
  });
  ```
2. 通过onAreaChange组件区域变化事件获取当前Text组件的宽度。
  ```
  Text((item == 2) ? '页签222222' : ('页签' + item))
    .fontWeight(index === this.focusIndex ? FontWeight.Bold : FontWeight.Normal)
    .onAreaChange((newValue: Area) => {
      if (index === this.focusIndex) {
        this.sizeValue = newValue.width;
      }
    });
  ```
3. 将宽度赋值给下划线，从而实现下划线与文字内容保持一致。
  ```
  if (index === this.focusIndex) {
    Column().width(this.sizeValue).height(2).backgroundColor(Color.Gray);
  }
  ```

完整示例参考如下：

```
@Entry
@Component
struct TabsExample {
  @State tabArray: number[] = [0, 1, 2, 3, 4];
  @State focusIndex: number = 0;
  private controller: TabsController = new TabsController();
  private scrollerForList: Scroller = new Scroller();
  @State sizeValue: Length = 0;

  build() {
    Column() {
      // 使用自定义页签组件
      List({ space: 20, initialIndex: 0, scroller: this.scrollerForList }) {
        ForEach(this.tabArray, (index: number, item: number) => {
          ListItem() {
            Column() {
              Text((item == 2) ? '页签222222' : ('页签' + item))
                .fontWeight(index === this.focusIndex ? FontWeight.Bold : FontWeight.Normal)
                .onAreaChange((newValue: Area) => {
                  if (index === this.focusIndex) {
                    this.sizeValue = newValue.width;
                  }
                });

              if (index === this.focusIndex) {
                Column().width(this.sizeValue).height(2).backgroundColor(Color.Gray);
              }
            };
          }
          .borderRadius(10).backgroundColor(0xFFFFFF)
          .height(50)
          .onClick(() => {
            this.controller.changeIndex(index);
            this.focusIndex = index;
            this.scrollerForList.scrollToIndex(index, true, ScrollAlign.CENTER);
          });

        }, (item: number) => JSON.stringify(item));
      }
      .chainAnimation(true)
      .edgeEffect(EdgeEffect.Spring)
      .listDirection(Axis.Horizontal)
      .height('50')
      .width('100%')
      .scrollBar(0);

      Tabs({ barPosition: BarPosition.Start, controller: this.controller }) {
        ForEach(this.tabArray, (item: number) => {
          TabContent() {
            Text('我是页面 ' + item + ' 的内容')
              .fontSize(30);
          };
        });
      }.barHeight(0)
      .onChange((index: number) => {
        // currentIndex控制TabContent显示页签
        this.focusIndex = index;
        this.scrollerForList.scrollToIndex(index, true, ScrollAlign.CENTER);
      });
    }
    .height('100%')
    .width('100%');
  }
}
```
