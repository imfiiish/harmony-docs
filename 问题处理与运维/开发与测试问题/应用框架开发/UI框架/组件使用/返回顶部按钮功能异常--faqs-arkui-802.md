---
title: "返回顶部按钮功能异常"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkui-802
fileName: faqs-arkui-802
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > UI框架 > 组件使用"
updated: "2026-10-27 10:02:20"
---
# 返回顶部按钮功能异常

#### 问题现象

商品详情页点击回到顶部按钮，页面向上滚动但未回到顶部，且滚动效果不连贯。

#### 背景知识

- List列表包含一系列相同宽度的列表项。
- Scroller可滚动容器组件的控制器，可以控制容器组件的滚动。
  - scrollTo：滑动到指定位置，可以设置动画效果。
  - scrollEdge：滚动到容器边缘，Scroll组件默认有动画，Grid、List、WaterFlow组件默认无动画。

#### 问题定位

1. 使用DevEco Testing查看滚动的组件，滚动组件为List，ListItem中是图片。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/lxUcBi-eSRuiCAqA9MHodQ/zh-cn_image_0000002628557790.png?HW-CC-KV=V1&HW-CC-Date=20261205T121419Z&HW-CC-Expire=31536000000&HW-CC-Sign=69D05BAF23033CBFFD7F149B1EA493BA65CC7A6757FB7F20F50F45761A73B15B)
2. 检查List组件的滑动控制器Scroller，滑动位置是否设置有误，是否设置了滑动动画。

#### 分析结论

点击返回顶部按钮时，List组件的滑动控制器Scroller设置的滑动位置未设置到顶部，且未配置动画属性。

#### 修改建议

点击返回顶部按钮时，使用scrollTo或scrollEdge来实现滚动到顶部，并同时设置滚动动画效果。

```
@Entry
@Component
struct ListExample {
  private arr: number[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20];
  private scroller: Scroller = new Scroller();

  build() {
    Column() {
      List({ space: 20, initialIndex: 0, scroller: this.scroller }) {
        ForEach(this.arr, (item: number) => {
          ListItem() {
            Text('' + item)
              .width('100%')
              .height(100)
              .fontSize(16)
              .textAlign(TextAlign.Center)
              .borderRadius(10)
              .backgroundColor(0xFFFFFF)
          }
        }, (item: string) => item)
      }
      .listDirection(Axis.Vertical) // 排列方向
      .scrollBar(BarState.Off)
      .friction(0.6)
      .edgeEffect(EdgeEffect.Spring) // 边缘效果设置为Spring
      .onAppear(() => {
        this.scroller.scrollToIndex(0, false, ScrollAlign.CENTER);
      })
      .width('90%')
      .height('94%')

      Button('返回顶部')
        .onClick(() => {
          this.scroller.scrollTo({
            // 设置滚动到顶部，并配置动画
            xOffset: 0, yOffset: 0, animation: {
              duration: 1000
            }
          });
        })
        .margin(3)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(0xDCDCDC)
    .padding({ top: 5 })
  }
}
```
