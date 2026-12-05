---
title: "How do I set the font of the Text component so that it is not affected by the scaling of the display size in system settings?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-248
fileName: faqs-arkui-248
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:06"
---
# How do I set the font of the Text component so that it is not affected by the scaling of the display size in system settings?

Currently, methods such as **px2fp()** and **px2vp()** do not update in real-time after the system display size is changed. The default unit for fonts is fp, and the screen pixel unit is px. You can use the pixel unit to set the font size. The following is an example.

```
@Entry
@Component
struct CustomFontSetting {
  @State message: string = 'hello world';

  build() {
    Column() {
      Text(this.message)
        .fontSize(53) // Default unit is fp, which changes with system display size.
      Text(this.message)
        .fontSize(this.getUIContext().fp2px(160) + 'px') // Use pixel units, unaffected by system display size.
      Blank()
        .color(0xff0000)
        .height(30)
        .width(226)
        .margin({ bottom: 20 }) // Default unit vp changes with system display size.
      Blank()
        .color(0xff0000)
        .height(30 + 'px')
        .width(this.getUIContext().vp2px(672) + 'px') // Use pixel units, unaffected by system display size.
    }
  }
}
```
