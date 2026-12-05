---
title: "How do I use a custom decorator in ArkTS?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkts-78
fileName: faqs-arkts-78
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > ArkTS > ArkTS Programming Language"
updated: "2026-05-15 01:46:58"
---
# How do I use a custom decorator in ArkTS?

ArkTS supports the TS decorator syntax earlier than TS5.0 (such as TS4.x and earlier versions). For details about the definition and runtime behavior of the decorators, see the [TS official documents](https://www.typescriptlang.org/docs/handbook/decorators.html).

If a decorator is defined in an .ets file, it must comply with the [TypeScript to ArkTS Cookbook](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide). For example, it cannot use **any**.

Refer to the code snippet below.

```
function MyDescriptor(target: Object, key: string, descriptor: PropertyDescriptor) {
  const originalMethod: Function = descriptor.value
  descriptor.value = (...args: Object[]) => {
    // Get the name, input parameters, and return value of the decorated method
    console.log(`Calling ${target.constructor?.name} method ${key} with argument: ${args}`)
    const result: Object = originalMethod(...args)
    console.log(`Method ${key} returned: ${result}`)
    return result
  }
  return descriptor
}

@Entry
@Component
export struct MyDescriptorCom {
  @State message: string = 'Hello World';

  @MyDescriptor
  demoFunc(str: string) {
    return str
  }

  aboutToAppear(): void {
    this.demoFunc('DemoTest')
  }

  build() {
    Row() {
      Column() {
        Text(this.message)
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

Due to the ArkTS runtime limitations, the current version does not support the application of multiple custom decorators at the same time.
