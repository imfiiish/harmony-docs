---
title: "wrapBuilder"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-wrapbuilder
fileName: ts-universal-wrapbuilder
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Component Extension Decorators"
updated: "2026-12-02 12:00:12"
---
# wrapBuilder

The **wrapBuilder** function encapsulates global @Builder functions to improve code maintainability. For details, see [wrapBuilder: Encapsulating Global @Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder).

The initial APIs of this module are supported since API version 11.

Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### wrapBuilder

wrapBuilder<Args extends Object[]>(builder: (...args: Args) => void): WrappedBuilder<Args>

A template function that returns a **WrappedBuilder** object. The template parameter **Args extends Object[]** represents the parameter list of the builder function to be encapsulated.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | (...args: Args) => void | Yes | Global function decorated with @Builder. |

**Return value**

| Type | Description |
| --- | --- |
| [WrappedBuilder<Args>](#wrappedbuilder) | **WrappedBuilder** object. |

**Example**

```
@Builder
function MyBuilder(value: string, size: number) {
  Text(value)
    .fontSize(size)
}
let builderVar: WrappedBuilder<[string, number]> = wrapBuilder(MyBuilder);
```

#### WrappedBuilder

Implements the encapsulation class for @Builder functions. The template parameter **Args extends Object[]** must match the parameter type list of the @Builder function.

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| builder | (...args: Args) => void | No | No | Global function decorated with @Builder. |

#### constructor

constructor(builder: (...args: Args) => void)

A constructor used to create a **WrappedBuilder** instance.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.ArkUI.ArkUI.Full

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| builder | (...args: Args) => void | Yes | Global function decorated with @Builder. |

**Example**

```
@Builder
function MyBuilder(value: string, size: number) {
  Text(value)
    .fontSize(size)
}
let builderVar: WrappedBuilder<[string, number]> = new WrappedBuilder<[string, number]>(MyBuilder);
```
