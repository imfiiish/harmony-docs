---
title: "How do I implement forcibly refreshing the page data when switching tabs?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-468
fileName: faqs-arkui-468
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# How do I implement forcibly refreshing the page data when switching tabs?

**Question**

When switching between tabs, data is not refreshed. How do I ensure that data is refreshed each time I click tabs, including level-1 and level-2 tabs?

**Solution**

You can send the specified event **refreshTable** by calling **emitter.emit('refreshTable')** on the main page to forcibly refresh the page data. That is, the event is triggered when the tab is switched to **index=0**, and the child component drives the view refresh through through changes in the counter.

The sample code is as follows:

```
import { SubTabContent } from './SubTabContent'
import { emitter } from '@kit.BasicServicesKit'

@Entry
@Component
export struct TabContentExample {
  @State fontColor: string = '#182431'
  @State selectedFontColor: string = '#007DFF'
  @State currentIndex: number = 0
  @State selectedIndex: number = 0
  @State refreshFlag: boolean = true
  private controller: TabsController = new TabsController()

  @Builder
  tabBuilder(index: number) {
    Column() {
      Text(`Tab${index + 1}`)
        .fontColor(this.selectedIndex === index ? this.selectedFontColor : this.fontColor)
        .fontSize(20)
        .fontWeight(500)
        .lineHeight(14)
    }.width('100%')
  }

  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End, controller: this.controller }) {
        TabContent() {
          Column() {
            SubTabContent()
          }
          .width('100%')
        }.tabBar(this.tabBuilder(0))

        TabContent() {
          Column() {
            Text('Tab2')
              .fontSize(36)
              .fontColor('#182431')
              .fontWeight(500)
              .opacity(0.4)
              .margin({ top: 30, bottom: 56.5 })
            Divider()
              .strokeWidth(0.5)
              .color('#182431')
              .opacity(0.05)
          }.width('100%')
        }.tabBar(this.tabBuilder(1))
      }
      .vertical(false)
      .barHeight(56)
      .onChange((index: number) => {
        this.currentIndex = index
        this.selectedIndex = index
        if (index === 0) {
          // Data carried by the event.
          let eventData: emitter.EventData = {
            data: {}
          };
          // Send the specified event through emitter.emit('refreshTable').
          emitter.emit("refreshTable", eventData);
        }
      })
      .onAnimationStart((index: number, targetIndex: number, event: TabsAnimationEvent) => {
        if (index === targetIndex) {
          return
        }
        // selectedIndex controls the color switching for the image and text in the custom tab bar.
        this.selectedIndex = targetIndex
      })
      .width('100%')
      .height('100%')
      .backgroundColor('#F1F3F5')
      .margin({ top: 38 })
    }
    .width('100%')
    .height('100%')
    .padding({
      bottom: 30
    })
  }
}
```

On the child page, use **emitter.on('refreshTable')** to continuously subscribe to the event to refresh data.

Refer to the following code:

```
import { emitter } from '@kit.BasicServicesKit';

@Component
export struct SubTabContent {
  @State counter: number = 0

  aboutToAppear(): void {
    // The Tabs child component subscribes to the event continuously through emitter.on('refreshTable') to refresh data.
    emitter.on("refreshTable", () => {
      this.counter += 1
    });
  }

  build() {
    Text(`Switch tabs to refresh data${this.counter}`)
  }
}
```
