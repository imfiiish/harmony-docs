---
title: "如何使用AOP接口实现重复插桩或替换"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkts-72
fileName: faqs-arkts-72
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > ArkTS语言 > 方舟编程语言（ArkTS）"
updated: "2026-10-27 03:20:30"
---
# 如何使用AOP接口实现重复插桩或替换

AOP提供的接口支持方法插桩或替换。

采用addBefore（方法调用前插桩）作为参考例子，重复插桩时，后插入的代码段先执行。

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
