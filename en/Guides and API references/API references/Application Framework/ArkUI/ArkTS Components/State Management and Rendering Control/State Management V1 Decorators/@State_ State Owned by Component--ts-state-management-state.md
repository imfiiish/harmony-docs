---
title: "@State: State Owned by Component"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-state
fileName: ts-state-management-state
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 12:00:10"
---
# @State: State Owned by Component

**@State** is used for [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to convert common variables within a custom component into state variables. When the state variables change, the UI in the component is re-rendered. It is applicable to scenarios where mutable states need to be managed within a component.

For details, see [@State Decorator: State Owned by Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state).

This decorator is supported since API version 7.

#### @State

const State: PropertyDecorator

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example**

```
@Entry
@Component
struct StateExample {
  @State count: number = 0; // State variable.

  build() {
    Column() {
      Text(`${this.count}`)
    }
  }
}
```
