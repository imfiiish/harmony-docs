---
title: "What are the differences between .ets and .ts files and how do I call methods defined in the files?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-53
fileName: faqs-arkts-53
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:54"
---
# What are the differences between .ets and .ts files and how do I call methods defined in the files?

ArkTS is developed based on and compatible with the TS syntax and inherits all features of TS. It extends declarative UI capabilities based on TS, enabling you to develop high-performance applications in a simpler and more natural way. You are advised to use ArkTS to develop UI related content. TS can be used to develop service logic related content.

TS does not support calling of methods defined in .ets files.

However, ETS can call the methods defined in .ts files. You can use the import and export syntax in ES6 to export the methods in .ts files and import them into .ets files for invoking.

Refer to the code snippet below.

```
// Declare and export the method 'test' for external file import calls
export default function test() {
  // to do something
}
```

```
// Introduce the method defined in the ts file
import test from './ExportTest';

@Entry
@Component
struct eventTestExample {
  build() {
    Button('test')
      .onClick(() => {
        test(); // Call the methods defined in the ts file
      })
  }
}
```
