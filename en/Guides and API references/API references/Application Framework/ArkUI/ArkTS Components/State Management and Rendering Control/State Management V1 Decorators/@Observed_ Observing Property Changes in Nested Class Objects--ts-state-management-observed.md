---
title: "@Observed: Observing Property Changes in Nested Class Objects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-observed
fileName: ts-state-management-observed
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 11:59:59"
---
# @Observed: Observing Property Changes in Nested Class Objects

**@Observed** is a class decorator used in [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to observe property changes of nested class objects.

For details, see [@Observed and @ObjectLink Decorators: Observing Property Changes in Nested Class Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink).

This decorator is supported since API version 7.

#### @Observed

const Observed: ClassDecorator

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
// Use @Observed to make the property changes of the Info class observable by the ArkUI framework.
@Observed
class Info {
  name: string;
  constructor(name: string) {
    this.name = name;
  }
}

@Entry
@Component
struct Index {
  @State info: Info = new Info('Tom');
  build() {
    Column() {
      Text(`name: ${this.info.name}`)
    }
  }
}
```
