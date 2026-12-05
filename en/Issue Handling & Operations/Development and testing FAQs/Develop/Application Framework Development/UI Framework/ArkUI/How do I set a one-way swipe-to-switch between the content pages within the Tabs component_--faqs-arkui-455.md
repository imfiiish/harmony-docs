---
title: "How do I set a one-way swipe-to-switch between the content pages within the Tabs component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-455
fileName: faqs-arkui-455
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# How do I set a one-way swipe-to-switch between the content pages within the Tabs component?

**Background**

[scrollable](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-tabs#scrollable): sets whether swipe-to switch between pages in the Tabs component is allowed. By default, it supports swiping in both left and right directions.

**gesture**: frequently used for binding gestures, such as [TapGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-tapgesture), [LongPressGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-longpressgesture), [PanGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pangesture), [PinchGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pinchgesture), [RotationGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-rotationgesture), and [SwipeGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-swipegesture).

**Solution**

1. Create the PanGestureOptions for the active gesture, and specify the swiping direction to the right.
  panOption: PanGestureOptions = new PanGestureOptions({ direction: PanDirection.Right })
2. Bind gesture to the parent component of the content of each tab except the first one, specifying it as the panOption created in the first step.
  .gesture(PanGesture(this.panOption))

The sample code is as follows:

```
@Component
struct TabsPageSwitching {
  @State currentIndex: number = 0;
  private controller: TabsController = new TabsController();
  private panOption: PanGestureOptions = new PanGestureOptions({ direction: PanDirection.Right });

  @Builder
  tabBuilder(index: number, name: string) {
    Column() {
      Text(name)
        .fontSize(16)
        .lineHeight(22)
        .margin({ top: 16, bottom: 16 })
        .fontColor(this.currentIndex === index ? Color.Blue : Color.Black)

      Divider()
        .strokeWidth(2)
        .color(Color.Blue)
        .opacity(this.currentIndex === index ? 1 : 0)
    }
    .width('100%')
  }

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.Start, index: this.currentIndex, controller: this.controller }) {
        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor(Color.Green)
        }
        .tabBar(this.tabBuilder(0, 'Tab1'))

        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor(Color.Pink)
            .gesture(PanGesture(this.panOption))
        }
        .tabBar(this.tabBuilder(1, 'Tab2'))

        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor(Color.Orange)
            .gesture(PanGesture(this.panOption))
        }
        .tabBar(this.tabBuilder(2, 'Tab3'))
      }
      .vertical(false)
      .barMode(BarMode.Fixed)
      .barWidth(360)
      .barHeight(56)
      .animationDuration(200)
      .onChange((index: number) => {
        this.currentIndex = index;
      })
      .width('100%')
      .height(296)
      .margin({ top: 52 })
    }
    .width('100%')
  }
}
```
