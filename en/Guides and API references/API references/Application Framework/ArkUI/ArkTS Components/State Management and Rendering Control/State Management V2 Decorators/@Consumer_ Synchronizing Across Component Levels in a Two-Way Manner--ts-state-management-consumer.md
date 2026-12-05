---
title: "@Consumer: Synchronizing Across Component Levels in a Two-Way Manner"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-consumer
fileName: ts-state-management-consumer
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 11:59:28"
---
# @Consumer: Synchronizing Across Component Levels in a Two-Way Manner

[@Provider](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-provider) and **@Consumer** are used together in [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2) to implement bidirectional data synchronization across component levels. **@Consumer** decorates a data consumer to obtain data from a data source. It is applicable to scenarios where states need to be shared and synchronized between multi-level nested components. This avoids complex operations of transferring data level by level through multi-level components and simplifies cross-level state management. If the variable decorated with **@Consumer** does not find the variable decorated with **@Provider** with the matching alias in the component tree, it uses its own initial value and does not perform data synchronization.

For details, see [@Provider and @Consumer Decorators: Synchronizing Across Component Levels in a Two-Way Manner](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer).

This decorator is supported since API version 12.

#### @Consumer

const Consumer: (aliasName?: string) => PropertyDecorator

Decorates a data consumer to obtain data from a data source. It is used together with **@Provider** in state management V2 to implement bidirectional data synchronization across component levels. If the variable decorated with **@Consumer** does not find the variable decorated with **@Provider** with the matching alias in the component tree, it uses its own initial value and does not perform data synchronization.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Widget capability:** This API can be used in ArkTS widgets since API version 23.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aliasName | string | No | Alias, which is used as the matching identifier for bidirectional data synchronization between variables decorated with **@Consumer** and **@Provider**. The alias must be the same as that of the **@Provider** decorated variable. By default, the alias is the variable name. |

**Return value**

| Type | Description |
| --- | --- |
| PropertyDecorator | Property decorator. You do not need to concern yourself with this return value. |

**Example:**

```
@Entry
@ComponentV2
struct Index {
  // The @Provider decorated variable provides the data.
  @Provider() str: string = 'aaa';

  build() {
    Column() {
      Child()
    }
  }
}

@ComponentV2
struct Child {
  // The @Consumer decorated variable consumes the data.
  @Consumer() str: string = '';

  build() {
    Column() {
      Text(`${this.str}`)
    }
  }
}
```
