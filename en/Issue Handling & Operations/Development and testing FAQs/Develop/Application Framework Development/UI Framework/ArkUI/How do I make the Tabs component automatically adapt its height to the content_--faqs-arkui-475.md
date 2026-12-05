---
title: "How do I make the Tabs component automatically adapt its height to the content?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-475
fileName: faqs-arkui-475
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# How do I make the Tabs component automatically adapt its height to the content?

You can set **height('auto')** for the **Tabs** component. The code snippet is as follows:

```
@Entry
@Component
struct Index {
  build() {
    Column() {
      Tabs() {
        TabContent() {
          Row() {
            Text('hello')
          }
          .width('100%')
        }
      }
      .height('auto')
      .barBackgroundColor(Color.Orange)
      .barHeight(0)
    }
    .height('100%')
    .width('100%')
  }
}
```
