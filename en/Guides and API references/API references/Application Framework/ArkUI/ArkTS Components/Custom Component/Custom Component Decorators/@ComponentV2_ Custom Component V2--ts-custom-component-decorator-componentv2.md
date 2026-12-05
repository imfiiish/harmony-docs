---
title: "@ComponentV2: Custom Component V2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-decorator-componentv2
fileName: ts-custom-component-decorator-componentv2
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > ArkTS Components > Custom Component > Custom Component Decorators"
updated: "2026-12-02 11:59:28"
---
# @ComponentV2: Custom Component V2

**@ComponentV2** is primarily used with state management V2. Compared with [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component), **@ComponentV2** supports deep observation and deep listening of objects. The decorator is highly easy to use and extensible, and is suitable for scenarios requiring deep observation of nested object states. Unless otherwise specified, custom components decorated with **@ComponentV2** behave the same as those decorated with **@Component**.

See the development guide: [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2).

- The initial APIs of this decorator are supported since API version 12. New APIs in later versions are marked with superscripts to indicate their initial versions.
- Since API version 26.0.0, the [ComponentOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-parameter#componentoptions) parameter of @ComponentV2 supports the optional attributes reusePool and poolAccepts for configuring the global reuse pool. See the development guide: [Global Reuse: Centralized Component Recycling and Reuse](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-reuse-pool).

#### @ComponentV2

const ComponentV2: ClassDecorator & ((options: ComponentOptions) => ClassDecorator)

**Widget capability**: This API can be used in ArkTS widgets since API version 23.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [ComponentOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-parameter#componentoptions) | No | Options of the **@ComponentV2** decorator. Pass this parameter for custom configuration when the component freezing or global reuse feature needs to be enabled. If not specified, both the component freezing and global reuse features are disabled. |

**Return value**

| Type | Description |
| --- | --- |
| ClassDecorator | Class decorator. Developers do not need to pay attention to this return value. |

**Example**

```
@Entry
@ComponentV2({ freezeWhenInactive: true }) // Enable the component freezing feature.
struct MyComponent {
  build() {
    Column() {
      Text('Hello World!')
    }
  }
}
```
