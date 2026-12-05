---
title: "@Provider: Synchronizing Across Component Levels in a Two-Way Manner"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-provider
fileName: ts-state-management-provider
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V2 Decorators"
updated: "2026-12-02 12:00:10"
---
# @Provider: Synchronizing Across Component Levels in a Two-Way Manner

**@Provider** and [@Consumer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-consumer) are used together in [state management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v2) to implement bidirectional data synchronization across component levels. **@Provider** decorates a data provider to provide data for child components. It is applicable to scenarios where state data needs to be shared across multiple layers of components (with deep component layers) to avoid layer-by-layer data transfer. This simplifies the state management process and reduces the coupling between components.

For details, see [@Provider and @Consumer Decorators: Synchronizing Across Component Levels in a Two-Way Manner](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer).

This decorator is supported since API version 12.

#### @Provider

const Provider: (aliasName?: string) => PropertyDecorator

Decorates a data provider to provide data for child components. It is used together with **@Consumer** in state management V2 to implement bidirectional data synchronization across component levels.

**Model restriction:** This API can be used only in the stage model.

**Atomic service API:** This API can be used in atomic services since API version 12.

**Widget capability:** This API can be used in ArkTS widgets since API version 23.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Parameter Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| aliasName | string | No | Alias, which is used as the matching identifier for bidirectional data synchronization between variables decorated with **@Provider** and **@Consumer**. The alias must be the same as that of the **@Consumer** decorated variable. By default, the alias is the variable name. |

**Return value**

| Type | Description |
| --- | --- |
| PropertyDecorator | Property decorator. You do not need to concern yourself with this return value. |

**Example:**

```
@Entry
@ComponentV2
struct Index {
  // The @Provider decorated variable provides the original data.
  @Provider() str: string = 'aaa';

  build() {
    Column() {
      Text(`parent: ${this.str}`)
      Child()
    }
  }
}

@ComponentV2
struct Child {
  // The @Consumer decorated variable synchronizes data.
  @Consumer() str: string = '';

  build() {
    Column() {
      Text(`child: ${this.str}`)
    }
  }
}
```
