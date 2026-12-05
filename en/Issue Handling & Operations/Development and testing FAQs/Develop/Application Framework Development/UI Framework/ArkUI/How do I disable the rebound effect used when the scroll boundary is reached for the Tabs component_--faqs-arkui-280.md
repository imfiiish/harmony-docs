---
title: "How do I disable the rebound effect used when the scroll boundary is reached for the Tabs component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-280
fileName: faqs-arkui-280
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:07"
---
# How do I disable the rebound effect used when the scroll boundary is reached for the Tabs component?

You can add a **PanGesture** gesture to the edge **TabContent** components. Specifically, add a pan right gesture to the leftmost **TabContent**component, and add a pan left gesture to the rightmost **TabContent** component. The sample code is as follows:

```
@Component
export struct TabsNoRebound {
  @State currentIndex: number = 0;
  private fontColor: string = '#182431';
  private selectedFontColor: string = '#007DFF';
  private controller: TabsController = new TabsController();
  private panOptionR: PanGestureOptions = new PanGestureOptions({ direction: PanDirection.Right });
  private panOptionL: PanGestureOptions = new PanGestureOptions({ direction: PanDirection.Left });

  @Builder
  tabBuilder(index: number, name: string) {
    Column() {
      Text(name)
        .fontColor(this.currentIndex === index ? this.selectedFontColor : this.fontColor)
        .fontSize(16)
        .fontWeight(this.currentIndex === index ? 500 : 400)
        .lineHeight(22)
        .margin({
          top: 17,
          bottom: 7
        })
      Divider()
        .strokeWidth(2)
        .color('#007DFF')
        .opacity(this.currentIndex === index ? 1 : 0)
    }
    .width('100%')
  }

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.Start, controller: this.controller }) {
        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor('#00CB87')
        }
        .tabBar(this.tabBuilder(0, 'green'))
        .gesture(
          // Dragging to the right triggers this gesture event
          PanGesture(this.panOptionR)
            .onActionStart((event?: GestureEvent) => {
              console.info('Pan start');
            })
            .onActionUpdate((event?: GestureEvent) => {
              console.info('Pan onActionUpdate');
            })
            .onActionEnd(() => {
              console.info('Pan end');
            })
        )

        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor('#007DFF')
        }
        .tabBar(this.tabBuilder(1, 'blue'))

        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor('#FFBF00')
        }
        .tabBar(this.tabBuilder(2, 'yellow'))

        TabContent() {
          Column()
            .width('100%')
            .height('100%')
            .backgroundColor('#E67C92')
        }
        .tabBar(this.tabBuilder(3, 'pink'))
        .gesture(
          // Dragging to the left triggers this gesture event
          PanGesture(this.panOptionL)
            .onActionStart((event?: GestureEvent) => {
              console.info('Pan start');
            })
            .onActionUpdate((event?: GestureEvent) => {
              console.info('Pan onActionUpdate');
            })
            .onActionEnd(() => {
              console.info('Pan end');
            })
        )
      }
      .barMode(BarMode.Fixed)
      .barWidth(360)
      .barHeight(56)
      .onChange((index: number) => {
        this.currentIndex = index;
      })
      .width(360)
      .height(296)
      .margin({ top: 52 })
      .backgroundColor('#F1F3F5')
    }
    .width('100%')
  }
}
```
