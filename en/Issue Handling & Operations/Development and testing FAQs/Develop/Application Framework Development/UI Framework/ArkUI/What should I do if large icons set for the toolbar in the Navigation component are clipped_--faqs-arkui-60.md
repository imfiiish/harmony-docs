---
title: "What should I do if large icons set for the toolbar in the Navigation component are clipped?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-60
fileName: faqs-arkui-60
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:01"
---
# What should I do if large icons set for the toolbar in the Navigation component are clipped?

You can use the **scale** attribute to adjust the image size when it exceeds the toolbar height. The code snippet is as follows:

```
@Entry
@Component
struct NavigationExample {
  build() {
    Column() {
      Navigation() {
      }.toolbarConfiguration(this.navigationToolbar)
    }
    .height('100%')
    .width('100%')
    .backgroundColor(Color.Gray)
  }

  @Builder
  navigationToolbar() {
    Row() {
      Column() {
        Image($r('app.media.icon')).width(24)
      }.layoutWeight(1)

      Column() {
        Image($r('app.media.icon')).width(24).scale({ x: 2, y: 2 })
      }.layoutWeight(1)

      Column() {
        Image($r('app.media.icon')).width(24)
      }.layoutWeight(1)
    }
    .height(34)
    .width('100%').backgroundColor(Color.White)
  }
}
```

**Reference**

[Transformation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-transformation)
