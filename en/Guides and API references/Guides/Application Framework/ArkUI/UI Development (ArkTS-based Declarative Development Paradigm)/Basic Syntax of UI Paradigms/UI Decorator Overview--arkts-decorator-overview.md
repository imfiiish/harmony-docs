---
title: "UI Decorator Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-decorator-overview
fileName: arkts-decorator-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms"
updated: "2026-12-02 11:50:21"
---
# UI Decorator Overview

In the declarative UI development paradigm, the UI is the running result of the program state, and changes in state drive UI updates. ArkUI provides a set of decorator mechanisms that enable you to conveniently define and manage state variables, achieving data-UI linkage.

The following table lists the V2 state management decorators in ArkUI.

| V2 State Management Decorator | Decorator Description |
| --- | --- |
| [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2) | Creates a custom component. |
| [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local) | Component internal state. |
| [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param) | Component external input. |
| [@Once](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-once) | Synchronizes once during initialization. |
| [@Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-event) | Standardizes component output. |
| [@Provider](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer) | Two-way synchronization with descendant state. |
| [@Consumer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer) | Two-way synchronization with ancestor state. |
| [@Monitor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-monitor) | Asynchronously monitors state variable changes. |
| [@SyncMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-syncmonitor) | Synchronously monitors state variable changes. |
| [@Computed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-computed) | Computed property. |
| [@ObservedV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace) | Marks a class as observable. |
| [@Trace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace) | Marks a class property as observable. |
| [@Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-type) | Marks the type of a class property. |
| [@ReusableV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-reusablev2) | Marks a component as reusable. |

The following table lists the V1 state management decorators in ArkUI.

| V1 State Management Decorator | Description |
| --- | --- |
| [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) | Creates a custom component. |
| [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) | Basic state variable. |
| [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop) | Establishes one-way synchronization between the parent and child states. |
| [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link) | Establishes two-way synchronization between the parent and child states. |
| [@ObjectLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) | Observes the changes of nested class object attributes. |
| [@Provide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume) | Establishes two-way synchronization with the descendant states. |
| [@Consume](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume) | Establishes two-way synchronization with the ancestor state. |
| [@Watch](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch) | Observes state variable changes. |
| [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink) | Establishes two-way data synchronization with the corresponding attribute in the AppStorage. |
| [@StorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storageprop) | Establishes one-way data synchronization with the corresponding attribute in the AppStorage. |
| [@LocalStorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstoragelink) | Establishes two-way data synchronization with the corresponding attribute in the LocalStorage. |
| [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) | Establishes one-way data synchronization with the corresponding attribute in the LocalStorage. |
| [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) | Marks the class observable. |
| [@Track](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-track) | Class object attribute-level update. |
| [@Reusable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-reusable) | Marks the component reusable. |

The following table lists the common UI decorators in ArkUI.

| Common Decorator | Decorator Description |
| --- | --- |
| [@Entry](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-entry#entry) | Marks a page entry. |
| [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder) | Custom builder function. |
| [@LocalBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localbuilder) | Maintains component relationships. |
| [@BuilderParam](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builderparam) | References a @Builder function. |
| [@Styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style) | Defines reusable component styles. |
| [@Extend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-extend) | Defines extended component styles. |
| [@AnimatableExtend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animatable-extend) | Defines animatable attributes. |
| [@Require](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-require) | Validates constructor parameters. |
| [@Env](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-env-system-property) | Environment variable. |
