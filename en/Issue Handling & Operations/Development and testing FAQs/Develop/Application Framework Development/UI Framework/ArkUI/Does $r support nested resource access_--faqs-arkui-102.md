---
title: "Does $r support nested resource access?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-102
fileName: faqs-arkui-102
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:03"
---
# Does $r support nested resource access?

Currently, $r does not support nesting. The second parameter needs to be assigned the corresponding string value of the application resource obtained through **ResourceManager**. The sample code is as follows:

```
@Entry
@Component
struct Page16 {
  context = this.getUIContext();

  build() {
    Row() {
      Column() {
        Text($r('app.string.EntryAbility1_label2',
          this.context.getHostContext()!.resourceManager.getStringSync($r('app.string.EntryAbility_label'))))// path: resources\base\element\string.json
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

**Reference**

[ResourceManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager#resourcemanager)
