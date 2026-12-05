---
title: "@ObservedV2: Observing Class Property Changes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-observedv2
fileName: ts-state-management-observedv2
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 11:59:59"
---
# @ObservedV2: Observing Class Property Changes

**@ObservedV2** is a class decorator used in [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2). **@ObservedV2** is used together with [@Trace](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-trace) to decorate classes and class properties, enhancing the observation capability for decorated classes and properties. Compared with [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-observed) in [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1), **@ObservedV2** provides more fine-grained, property-level in-depth observation capabilities. It is suitable for scenarios where changes in nested object properties need to be precisely tracked to drive UI updates, effectively improving the performance and flexibility of state management.

For details, see [@ObservedV2 and @Trace Decorators: Observing Class Property Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace).

This decorator is supported since API version 12.

#### @ObservedV2

const ObservedV2: ClassDecorator

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Widget capability:** This API can be used in ArkTS widgets since API version 12.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
// Use @ObservedV2 to enable the Son class to have in-depth observation capabilities (state management V2).
@ObservedV2
class Son {
  // Use @Trace to mark the property to be observed. When the property changes, UI refresh is triggered.
  @Trace age: number = 100;
}
class Father {
  son: Son = new Son();
}
@Entry
@ComponentV2
struct Index {
  father: Father = new Father();

  build() {
    Column() {
      Text(`${this.father.son.age}`)
        // Set a click event. After a click is made, the value of age increases by 1. The UI is automatically refreshed due to @Trace.
        .onClick(() => {
          this.father.son.age++;
        })
    }
  }
}
```
