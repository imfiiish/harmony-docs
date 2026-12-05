---
title: "@LocalBuilder Decorator: Maintaining Component Relationships"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-localbuilder
fileName: ts-universal-localbuilder
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Component Extension Decorators"
updated: "2026-12-02 11:59:56"
---
# @LocalBuilder Decorator: Maintaining Component Relationships

**@LocalBuilder** provides the same functionality as the local [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-builder-dynamic), and can better determine the parent-child relationships of components and state management than the local @Builder. For the development guide, see [@LocalBuilder Decorator: Maintaining Component Relationships](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localbuilder).

- The initial APIs of this decorator are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### @LocalBuilder

const LocalBuilder: MethodDecorator

**Model restriction:** This API can be used only in the stage model.

**Widget capability**: This API can be used in ArkTS widgets since API version 12.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
class ReferenceType {
  paramString: string = '';
}

@Entry
@Component
struct Parent {
  @State variableValue: string = 'Hello World';

  // Use the @LocalBuilder decorator to define a builder function, maintaining the parent-child relationship of components and state management.
  // Pass reference type parameters to listen for changes to state variables.
  @LocalBuilder
  citeLocalBuilder(params: ReferenceType) {
    Row() {
      Text(`UseStateVarByReference: ${params.paramString}`)
    }
  }

  build() {
    Column() {
      // Call the builder function defined by @LocalBuilder, and pass in reference type parameters that contain state variables.
      this.citeLocalBuilder({ paramString: this.variableValue })
      Button('Click me')
        .onClick(() => {
          // After clicking, the state variable is modified and the UI automatically refreshes.
          this.variableValue = 'Hi World';
        })
    }
  }
}
```
