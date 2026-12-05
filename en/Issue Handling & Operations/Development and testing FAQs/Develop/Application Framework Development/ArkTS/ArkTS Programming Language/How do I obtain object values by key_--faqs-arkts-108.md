---
title: "How do I obtain object values by key?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-108
fileName: faqs-arkts-108
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:03"
---
# How do I obtain object values by key?

ArkTS does not support field access through indexes. To use indexes, consider **Record<key, value>**. Refer to the code snippet below.

```
class Student {
  data: Record<string, string> = { 'name': 'aaa', 'age': 'bbb' };
}

@Entry
@Component
struct KeyObject {
  build() {
    Column() {
      Button('click')
        .onClick(() => {
          let student = new Student();
          console.info(`${student.data['name']}`);
        })
    }
    .justifyContent(FlexAlign.Center)
    .alignItems(HorizontalAlign.Center)
    .width('100%')
    .height('100%')
  }
}
```
