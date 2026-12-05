---
title: "How do I resolve the scrolling conflict with two layers of Tabs components?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-19
fileName: faqs-arkui-19
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-11-13 02:32:09"
---
# How do I resolve the scrolling conflict with two layers of Tabs components?

Set **scrollable(false)** for the outer **Tabs** component to implement a combination of nested bottom navigation and top navigation for the two layers of **Tabs** components. The sample code is as follows:

```
@Entry
@Component
struct TwoLayerTabNestedSliding {
  build() {
    Column() {
      Tabs({ barPosition: BarPosition.End }) {
        TabContent() {
          Column() {
            Tabs() {
              TabContent() {
                Text('Focus on content')
              }
              .tabBar('follow with interest')
              TabContent() {
                Text('The content of the game')
              }
              .tabBar('game')
            }
          }
          .backgroundColor('#f08a34')
          .width('100%')
        }
        .tabBar('home page')
        TabContent() {
          Column() {
            Tabs() {
              TabContent() {
                Text('The content of technology')
              }
              .tabBar('science and technology')
              TabContent() {
                Text('The content of the video')
              }
              .tabBar('video')
            }
          }
          .backgroundColor('#f08a34')
          .width('100%')
        }
        .tabBar('find')
      }
      .scrollable(false)
    }
    .width('100%')
    .height('100%')
  }
}
```

[Restricting the Scrolling of the Navigation Bar](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-tabs#swiping-within-two-layer-nested-tabs)
