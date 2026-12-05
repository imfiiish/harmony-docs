---
title: "Component Extension Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-extend-components-overview
fileName: arkts-extend-components-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms > Component Extension"
updated: "2026-12-02 11:51:21"
---
# Component Extension Overview

ArkUI uses the @Builder decorator to provide developers with a code simplification solution. The decorator simplifies the UI development process through modular encapsulation, and derives the @BuilderParam, @LocalBuilder, and wrapBuilder mechanisms to form a reusable UI structure system.

The @Builder decorator is the cornerstone of the @BuilderParam decorator, @LocalBuilder decorator, and wrapBuilder mechanism.

#### @Builder Decorator

[@Builder decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder) is designed to build a modular and reusable UI structure. It cannot define state variables or call component lifecycle methods. It can only exchange data with the invoker through parameters.

#### @LocalBuilder Decorator

When using @Builder for inter-component data transfer, note that component hierarchy relationships may conflict with state management parent-child relationships. To solve this problem, the framework provides the [@LocalBuilder decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localbuilder).

#### @BuilderParam Decorator

When multiple scenarios share the same @Builder function, you can use the [@BuilderParam decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builderparam) to extend features for specific scenarios (similar to the slot placeholder mechanism). This decorator is used to receive and encapsulate the @Builder function.

#### wrapBuilder Mechanism

When multiple global @Builder functions with different UI structures exist on a page, the maintenance cost is high. The framework provides the [wrapBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder) mechanism to simplify code maintenance.

#### mutableBuilder Mechanism

Currently, [wrapBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-wrapbuilder) does not support secondary value assignment. That is, the UI does not change when @Builder is dynamically switched. The framework provides [mutableBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-mutablebuilder) to support dynamic @Builder switching.

#### @Styles Decorator

[@Styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style) is used to define component reuse styles. Multiple common styles can be extracted into one method and directly called at the component declaration position. You can use the @Styles decorator to quickly define and reuse custom styles.

#### @Extend Decorator

[@Extend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-extend) is used to define the component reuse style. It can extract the private attributes and private event settings of a specified component into a method and directly call the method in the component declaration position. You can use the @Extend decorator to quickly define and reuse the custom style of a specified component.

#### stateStyles Mechanism

[stateStyles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-statestyles) You can quickly set different styles based on the internal status of the component.

#### @AnimatableExtend Decorator

The [@AnimatableExtend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animatable-extend) decorator is used to customize the animated attribute method. In this attribute method, you can modify the attributes that cannot be animated. During animation execution, frame-by-frame callbacks are executed to change the values of non-animatable properties to allow them to achieve animation effects. Additionally, you can implement frame-by-frame layout effects by changing the values of animatable properties in the per-frame callback function.
