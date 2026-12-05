---
title: "@Local: Representing the Internal State of Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-local
fileName: ts-state-management-local
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 11:59:52"
---
# @Local: Representing the Internal State of Components

**@Local** is used in [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2) to represent the internal state of components, enabling the observation of variables within custom components. It is applicable to scenarios where partial states (such as counters and switch states) need to be maintained and observed within custom components. Using **@Local** can simplify the internal state management logic of components. When the state changes, the UI is automatically refreshed without manual management.

For details, see [@Local Decorator: Representing the Internal State of Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local).

This decorator is supported since API version 12.

#### @Local

const Local: PropertyDecorator

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Widget capability:** This API can be used in ArkTS widgets since API version 23.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
@Entry
@ComponentV2
struct LocalExample {
  @Local count: number = 0; // Define a Local variable.
  build() {
    Column() {
      Text(`${this.count}`)
    }
  }
}
```
