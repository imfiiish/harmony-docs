---
title: "How do I use the AOP API to implement repeated instrumentation or replacement?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-72
fileName: faqs-arkts-72
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:58"
---
# How do I use the AOP API to implement repeated instrumentation or replacement?

The AOP API supports repeated instrumentation or replacement of methods.

The following uses **addBefore** (instrumentation before method calling) as an example. During repeated instrumentation, the code segment instrumented later is preferentially executed.

```
import { util } from '@kit.ArkTS';

class Test {
  static data: string = "initData";

  static printData(): void {
    console.log("execute original printData");
  }
}

@Entry
@Component
struct Index {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            Test.printData();
            util.Aspect.addBefore(Test, "printData", true, (classObj: Test) => {
              console.log("execute before 1");
            });
            Test.printData();
            util.Aspect.addBefore(Test, "printData", true, (classObj: Test) => {
              console.log("execute before 2");
            });
            util.Aspect.addBefore(Test, "printData", true, (classObj: Test) => {
              console.log("execute before 3");
            });
            Test.printData();
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
