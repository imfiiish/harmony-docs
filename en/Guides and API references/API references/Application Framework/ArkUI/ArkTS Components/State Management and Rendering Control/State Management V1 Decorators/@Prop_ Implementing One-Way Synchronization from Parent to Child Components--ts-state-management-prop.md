---
title: "@Prop: Implementing One-Way Synchronization from Parent to Child Components"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-prop
fileName: ts-state-management-prop
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 12:00:04"
---
# @Prop: Implementing One-Way Synchronization from Parent to Child Components

**@Prop** is used for [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to receive values passed from external sources and establish a one-way synchronization relationship with parent components. When the state variables decorated with [@State](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-state) in the parent component change, the changes are synchronously updated to the corresponding **@Prop** decorated variables in the child component, triggering the child component to re-render. **@Prop** uses a unidirectional data flow mechanism. Changes to **@Prop** decorated variables in child components take effect only within the child components and are not synchronized back to the parent component. This is applicable when child components need to respond to state changes of parent components but do not need to modify the parent component's state reversely.

For details, see [@Prop Decorator: Implementing One-Way Synchronization from Parent to Child Components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop).

This decorator is supported since API version 7.

#### @Prop

const Prop: PropertyDecorator

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
@Component
struct Child {
  // Use @Prop to receive the value passed by the parent component and establish a unidirectional synchronization relationship with the parent component.
  // Data changes in the parent component will be synchronized to the child component, but changes in the child component will not be synchronized back to the parent component.
  @Prop message: string = 'Hi';

  build() {
    Column() {
      Text(this.message)
    }
  }
}

@Entry
@Component
struct Index {
  // Use @State to declare a state variable as the data source of the @Prop decorated variable.
  @State message: string = 'Hello';

  build() {
    Column() {
      // Create a child component Child and bind message to the @Prop decorated variable of the child component in one-way mode.
      Child({ message: this.message })
    }
  }
}
```
