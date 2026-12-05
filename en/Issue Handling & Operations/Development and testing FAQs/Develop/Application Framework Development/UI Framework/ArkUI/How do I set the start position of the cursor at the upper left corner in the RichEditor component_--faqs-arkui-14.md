---
title: "How do I set the start position of the cursor at the upper left corner in the RichEditor component?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-14
fileName: faqs-arkui-14
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:46:51"
---
# How do I set the start position of the cursor at the upper left corner in the RichEditor component?

You can pass the **Alignment.TopStart** parameter through the **align** attribute to set the cursor position at the upper left corner. The sample code is as follows:

```
// xxx.ets
@Entry
@Component
struct RichEditorExample {
  controller: RichEditorController = new RichEditorController();

  build() {
    Column() {
      RichEditor({ controller: this.controller })
        .align(Alignment.TopStart) // Set the starting position of the cursor to the upper left corner
        .height(200)
        .borderWidth(1)
        .borderColor(Color.Red)
        .width('100%')
    }
  }
}
```
