---
title: "@BuilderParam Decorator: Referencing the @Builder Function"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-builderparam-dynamic
fileName: ts-universal-builderparam-dynamic
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Component Extension Decorators"
updated: "2026-12-02 11:59:42"
---
# @BuilderParam Decorator: Referencing the @Builder Function

**@BuilderParam** is used to decorate variables that point to [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-builder-dynamic) functions, enabling a custom component to receive externally passed **@Builder** functions for custom rendering of UI content. It is suitable for scenarios where the parent component's UI building logic needs to be passed to a child component to achieve dynamic customization of component content.

For details, see the development guide: [@BuilderParam Decorator: Referencing the @Builder Function](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builderparam).

- This decorator is supported since API version 7. Updates will be marked with a superscript to indicate their earliest API version.

#### @BuilderParam

const BuilderParam: PropertyDecorator

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**Example**

```
@Component
struct Child {
  @Builder
  customBuilder() {
  }

  // Declare a variable pointing to an @Builder function using the @BuilderParam decorator.
  // The type is a function with no parameters and no return value, and the default value is the customBuilder inside the child component.
  @BuilderParam customBuilderParam: () => void = this.customBuilder;

  build() {
    Column() {
      // Call the builder function referenced by @BuilderParam to render the UI.
      this.customBuilderParam()
    }
  }
}

@Entry
@Component
struct Parent {
  @Builder
  componentBuilder() {
    Text(`Parent builder`)
  }

  build() {
    Column() {
      // Create the child component Child, and pass the parent component's componentBuilder to customBuilderParam.
      Child({ customBuilderParam: this.componentBuilder })
    }
  }
}
```
