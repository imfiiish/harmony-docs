---
title: "@Builder Decorator: Custom Builder Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-builder-dynamic
fileName: ts-universal-builder-dynamic
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Component Extension Decorators"
updated: "2026-12-02 11:59:28"
---
# @Builder Decorator: Custom Builder Function

Functions decorated with **@Builder** are also known as custom builder functions. They are used to encapsulate reusable UI building logic and can be called multiple times within a custom component, thereby reducing code duplication and improving the maintainability of UI building. It is suitable for scenarios where the same UI structure needs to be reused.

For details about the development guide, see [@Builder Decorator: Custom Builder Function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).

- This decorator is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### @Builder

const Builder: MethodDecorator

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Example**

```
@Entry
@Component
struct BuilderDemo {
  // Decorate this function with @Builder to make it a custom builder function for configuring and building the Text component.
  @Builder
  showTextBuilder() {
    Text('Hello World')
      .fontSize(30)
      .fontWeight(FontWeight.Bold)
  }

  @Builder
  showTextValueBuilder(param: string) {
    Text(param)
      .fontSize(30)
      .fontWeight(FontWeight.Bold)
  }

  build() {
    Column() {
      // No parameter.
      this.showTextBuilder()
      // With parameter.
      this.showTextValueBuilder('Hello @Builder')
    }
  }
}
```
