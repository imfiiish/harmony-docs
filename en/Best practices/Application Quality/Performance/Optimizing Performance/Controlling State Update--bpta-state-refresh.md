---
title: "Controlling State Update"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-state-refresh
fileName: bpta-state-refresh
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:53"
---
# Controlling State Update

In the declarative UI programming paradigm, the UI is a function of an application state, and a modification of the application state updates a corresponding UI. ArkUI uses the [MVVM](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-mvvm) pattern, where ViewModel is used to bind data and views. When data is updated, the views are updated. The following figure shows the effect.

**Figure 1**MVVM pattern of ArkUI

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/EGIfCqpDR-W5YjhxHd0BWA/en-us_image_0000002824005399.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=700D8F71FC186E055D2BA15119C7DB355E7B9CAFD265CB3CC9534BC5E69DD08F)

ArkUI provides a series of decorators, such as [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop), [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link), [@Provide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume), and [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage), to implement the capabilities of ViewModel. When a variable in a custom component is decorated by a decorator, the variable becomes a state variable. The change of the state variable triggers the UI rendering refresh.

#### Avoiding Unnecessary State Variables

- The management of state variables incurs certain overhead and should be used in proper scenarios. Marking ordinary variables as state variables may lead to performance deterioration. Therefore, you should remove redundant state variables.
- By computing the temporary variables instead of directly changing the state variables, ArkUI can query and render components only when the last state variable changes. Therefore, you can use temporary variables instead of state variables to reduce unnecessary behaviors and improve application performance.

For details, see [Avoiding Unnecessary State Variables](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management).

#### Minimizing the State Sharing Scope

- Improper use of state variables may cause redundant updates.
- If the service does not have strong requirements, select a proper decorator based on the minimum scope of state sharing to minimize the state sharing scope. During application development, states are classified into intra-component exclusive states and inter-component shared states based on the component granularity.

#### Reducing Unnecessary Level-by-Level Parameter Passing Operations

When the levels of components that share the state differ greatly, the state is passed on level by level. For all components involved in state passing, input parameters need to be added to receive the state and then pass the state to child components. Therefore, you need to [reduce unnecessary level-by-level parameter passing operations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management) and [select decorators based on state complexity](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management).

#### Splitting Complex States in Refined Mode

AppStorage boasts the widest application scope. To facilitate development, you can easily store various states in AppStorage for sharing, which usually results in a large amount of performance loss. For details about use cases, see [Splitting Complex States in Refined Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management).

#### Modifying Logic for States in a Centralized Manner

If the logic for modifying the state of multiple child components is similar, it is recommended that the state be modified in a single function to improve the reusability of the logic as well as the maintainability and testability of the code. For details about use cases, see [Modifying Logic for States in Centralized Manner](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management).

#### Accurately Controlling Component Refresh by Listening and Subscription

When multiple components depend on the same data source, direct association with the data source will trigger the update of all components each time the data source changes. The following policies can be used to accurately control component updates.

- Use the @Watch decorator in components to listen to data sources. When the data changes, the service logic is executed to ensure that only the specified components are updated.
- If the component relationship is complex or the components are from multiple levels, you can use EventHub or Emitter to release and subscribe to custom events. When a data source changes, an event is released. Components that depend on the data source obtain the data source change and process the service logic by subscribing to the event. In this way, the components can be accurately updated.
