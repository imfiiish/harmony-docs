---
title: "@ObjectLink: Observing Property Changes in Nested Class Objects"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-objectlink
fileName: ts-state-management-objectlink
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > State Management and Rendering Control > State Management V1 Decorators"
updated: "2026-12-02 11:59:56"
---
# @ObjectLink: Observing Property Changes in Nested Class Objects

**@ObjectLink** is used in [state management V1](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview#state-management-v1) to receive instances of classes decorated with [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-state-management-observed) and establish two-way data binding with the data source in the parent component. It is applicable to scenarios where nested class properties need to be observed and UI updates need to be triggered.

For details, see [@Observed and @ObjectLink Decorators: Observing Property Changes in Nested Class Objects](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink).

This decorator is supported since API version 7.

#### @ObjectLink

const ObjectLink: PropertyDecorator

**Widget capability:** This API can be used in ArkTS widgets since API version 9.

**Atomic service API:** This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Example:**

```
@Observed
class Info {
  name: string;
  constructor(name: string) {
    this.name = name;
  }
}

@Component
struct Child {
  @ObjectLink info: Info; // @ObjectLink receives the @State decorated variable of the parent component.
  build() {
    Column() {
      Text(`name: ${this.info.name}`)
    }
  }
}

@Entry
@Component
struct Index {
  @State info: Info = new Info('Tom');
  build() {
    Column() {
      Child({info: this.info}) // The @State decorated variable is used as the initial value of @ObjectLink.
    }
  }
}
```
