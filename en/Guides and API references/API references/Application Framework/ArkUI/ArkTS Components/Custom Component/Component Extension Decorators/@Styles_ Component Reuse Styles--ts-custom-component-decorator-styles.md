---
title: "@Styles: Component Reuse Styles"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-decorator-styles
fileName: ts-custom-component-decorator-styles
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Component Extension Decorators"
updated: "2026-12-02 12:00:10"
---
# @Styles: Component Reuse Styles

The **@Styles** decorator is used to extract multiple style settings into a method, which can be directly called at the component declaration site to define and reuse custom styles. It is suitable for scenarios where multiple components need to share the same styles, reducing repetitive code and improving the efficiency of maintaining style consistency.

For details about development guide, see [@Styles Decorator: Defining Reusable Component Styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style).

- The initial APIs of this decorator are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### @Styles

const Styles: MethodDecorator

**Widget capability**: This API can be used in ArkTS widgets since API version 9.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
@Entry
@Component
struct FancyUse {
  @State heightValue: number = 50;

  // Use the @Styles decorator to define a reusable style method.
  @Styles
  fancy() {
    .height(this.heightValue)
    .backgroundColor(Color.Blue)
    .onClick(() => {
      this.heightValue = 100;
    })
  }

  build() {
    Column() {
      Button('change height')
        // Call the fancy style method defined by @Styles to apply the reusable style.
        .fancy()
    }
    .height('100%')
    .width('100%')
  }
}
```
