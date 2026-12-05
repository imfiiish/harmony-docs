---
title: "@Watch: Getting Notified of State Variable Changes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-watch
fileName: ts-state-management-watch
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 12:00:16"
---
# @Watch: Getting Notified of State Variable Changes

**@Watch** is used in [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to listen for changes to state variables and trigger specified callback functions when the variables change. It applies to scenarios where linked logic, data synchronization, or derived value calculation needs to be automatically executed when a state variable changes.

For details, see [@Watch Decorator: Getting Notified of State Variable Changes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch).

This decorator is supported since API version 7. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### @Watch

const Watch: (value: string) => PropertyDecorator

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| value | string | Yes | Name of the callback function for listening to changes in the state variable. The function signature is (propertyName: string) => void, where propertyName indicates the name of the changed property. |

**Return value**

| Type | Description |
| --- | --- |
| PropertyDecorator | Property decorator. You do not need to concern yourself with this return value. |

**Example**

```
@Entry
@Component
struct Index {
  // Use @State to declare the state variable count and use @Watch to listen for changes to it.
  // When the value of count changes, the callback function named 'onChange' is automatically invoked.
  @State @Watch('onChange') count: number = 0;
  @State total: number = 0;

  // Listening callback function of @Watch. propertyName indicates the name of the changed property.
  onChange(propertyName: string): void {
    this.total += this.count;
  }

  build() {
    Column() {
      Text(`Total: ${this.total}`)
      Button('change')
        // Set a click event. After the click event is triggered, the value of count is incremented by 1, and the callback of @Watch is triggered.
        .onClick(() => {
          this.count++;
        })
    }
  }
}
```
