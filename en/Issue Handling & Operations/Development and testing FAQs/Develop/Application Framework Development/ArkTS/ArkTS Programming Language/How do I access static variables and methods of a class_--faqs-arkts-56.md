---
title: "How do I access static variables and methods of a class?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-56
fileName: faqs-arkts-56
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:55"
---
# How do I access static variables and methods of a class?

In ArkTS, static variables and methods belong to the class itself and cannot be accessed through **this**, which points to the class instance. To access static variables and static methods in a class, use the class name.

```
// Accessing static variables or executing static methods
class TestStatic {
  static aaa: string = '3333';

  static getAAA () {
    // console.log(this.aaa) Static variables cannot be accessed through this and can only be used in static methods
    return TestStatic.aaa;
  }
}
TestStatic.aaa;
```
