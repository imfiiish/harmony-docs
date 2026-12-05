---
title: "How do I obtain the class name of an object?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-87
fileName: faqs-arkts-87
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:47:00"
---
# How do I obtain the class name of an object?

You can obtain the instance of a class, and then obtain the class name through the **name** property of the constructor.

Refer to the code snippet below.

```
class TestClass {
  a: string = 'A';
  b: string = 'B';
}

let testClassObj: TestClass = new TestClass();

@Entry
@Component
struct Index {
  build() {
    Row() {
      Column() {
        Button('get Class Name')
          .onClick(() => {
            console.log('TestClass Name:', testClassObj.constructor.name);
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
