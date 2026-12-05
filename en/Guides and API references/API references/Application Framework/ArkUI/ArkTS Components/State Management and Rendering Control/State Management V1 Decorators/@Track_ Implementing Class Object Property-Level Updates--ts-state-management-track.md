---
title: "@Track: Implementing Class Object Property-Level Updates"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-track
fileName: ts-state-management-track
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 12:00:15"
---
# @Track: Implementing Class Object Property-Level Updates

**@Track** is used in [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to implement property-level precise observation by decorating specified properties of a class object. When a property decorated with **@Track** changes, the system updates only the UI components that depend on that property, thereby reducing unnecessary UI re-rendering. It is applicable to scenarios where a class object contains many properties and redundant UI refreshes need to be reduced to optimize rendering performance.

For details, see [@Track Decorator: Implementing Class Object Property-Level Updates](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-track).

This decorator is supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### @Track

const Track: PropertyDecorator

**Model restriction:** This API can be used only in the stage model.

**Widget capability:** This API can be used in ArkTS widgets since API version 11.

**Atomic service API:** This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
class Info {
  // Add the observation capability for the property decorated with @Track.
  @Track id: number;
  age: string = '';

  constructor(id: number) {
    this.id = id;
  }
}

@Entry
@Component
struct Index {
  @State info: Info = new Info(1);

  build() {
    Column() {
      Text(`id: ${this.info.id}`)
      Button('change')
        .onClick(() => {
          // Modify the property decorated with @Track to trigger a UI update.
          this.info.id++;
        })
    }
  }
}
```
