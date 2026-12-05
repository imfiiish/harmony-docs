---
title: "How can I determine whether instrumentation or replacement can be performed on an API?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-74
fileName: faqs-arkts-74
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:58"
---
# How can I determine whether instrumentation or replacement can be performed on an API?

Instrumentation and replacement can be performed on an API as long as the class and method exist at runtime and the **writable** field of the property descriptor of the methods is **true**.

To obtain the **writable** field of the property descriptor of a method, proceed as follows:

Create an **ObjectUtil** class and implement the **ObjectGetOwnPropertyDescriptor** method.

```
export class ObjectUtil {
  static ObjectGetOwnPropertyDescriptor(o: any, p: PropertyKey): PropertyDescriptor | undefined{
    return Object.getOwnPropertyDescriptor(o, p)
  }
}
```

Call the method to retrieve its property descriptor.

```
import { ObjectUtil } from '../utils/ObjectUtil'

class Test {
  static data: string = "initData";
  static printData(): void {
    console.log("execute original printData");
  }
}

@Entry
@Component
export  struct AOPReplaced {
  @State message: string = 'Hello World';

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            // Obtain the property descriptor of myMethod
            let des = ObjectUtil.ObjectGetOwnPropertyDescriptor(Test, 'printData')
            console.log('des',JSON.stringify(des))
            // Determine whether the writable field is true
            if (des && des.writable) {
              console.log('Method is writable');
            } else {
              console.log('Method is not writable or does not exist');
            }
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
