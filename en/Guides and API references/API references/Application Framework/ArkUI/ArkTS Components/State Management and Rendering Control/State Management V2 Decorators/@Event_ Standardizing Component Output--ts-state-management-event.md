---
title: "@Event: Standardizing Component Output"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-event
fileName: ts-state-management-event
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 11:59:42"
---
# @Event: Standardizing Component Output

**@Event** decorates a callback function, which is used as the output of a custom component in [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2). **@Event** is usually used together with [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-param). **@Param** transfers data from a parent component to its child component. **@Event** defines the callback for the child component to transfer messages to the parent component, which is applicable to scenarios where the parent component state change or event processing needs to be triggered in the child component.

For details, see [@Event Decorator: Standardizing Component Output](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-event).

This decorator is supported since API version 12.

#### @Event

const Event: PropertyDecorator

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Widget capability:** This API can be used in ArkTS widgets since API version 23.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
@Entry
@ComponentV2
struct Index {
  @Local name: string = 'Tom';

  build() {
    Column() {
      Child({
        name: this.name,
        changeFactory: (type: number) => {
          // @Event decorated function, which is used to modify the state variable in the parent component during implementation.
          if (type == 1) {
            this.name = 'Tom';
          } else if (type == 2) {
            this.name = 'Jerry';
          }
        }
      })
    }
  }
}

@ComponentV2
struct Child {
  @Param name: string = '';
  // @Event decorated function, which is used to pass messages to the parent component.
  @Event changeFactory: (type: number) => void = (type: number) => {};

  build() {
    Column() {
      Text(`name: ${this.name}`)
      Button('change to Tom')
        .onClick(() => {
          this.changeFactory(1);
        })
      Button('change to Jerry')
        .onClick(() => {
          this.changeFactory(2);
        })
    }
  }
}
```
