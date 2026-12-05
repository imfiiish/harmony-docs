---
title: "State Management Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview
fileName: arkts-state-management-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm State Management"
updated: "2026-12-02 11:50:09"
---
# State Management Overview

In previous examples, most of the pages built are static pages, which are delivered to the end user without having to be processed. If you are building dynamic, interactive pages, you need to master state management.

**Figure 1** State managed UI

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/36/v3/veMY25ajS8SwZIMT-XFSiA/en-us_image_0000002828548589.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=01292F3477A9D4E71A856E44FFB2A785EE6C0BAE082CD9F4C4CCCD26D7C66CCC)

In the preceding example, the interaction between the user and the application triggers an update in the text state, which in turn triggers re-rendering of the UI. As a result, the **Hello World** text changes to **Hello ArkUI**.

In the declarative UI framework, the UI is the execution result of the application state. You build a UI model in which the application runtime state is a parameter. When the parameter is changed, the UI as the return result is updated accordingly. This state-driven UI re-rendering process is called the state management mechanism in ArkUI.

Custom components have variables. A variable must be decorated by a decorator whenever the re-rendering of the UI depends on this variable. Otherwise, the UI is rendered only at initialization and will not be updated. The following figure shows the relationship between the state and view (UI).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/Df4FASyGQxms97hfleNHcg/en-us_image_0000002800108760.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=0AECC28E5B40AACCDE306544C247FCF8171217C10EABEDE5DA348D716168CA4D)

- View (UI): UI rendering, which is visual representation of the UI description in the **build** method and @Builder decorated method.
- State: data that drives UI re-rendering. State data is changed through component event methods, which in turn causes the UI to re-render.

Before implementing state management, you need to understand the basic syntax of the UI paradigm. You are advised to read [Basic Syntax Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-basic-syntax-overview), [Declarative UI Description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-declarative-ui-description), [State Management Terms](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-glossary), and [Creating a Custom Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components) in advance.

Currently, the state management can be used only in the UI main thread and cannot be used in child threads, Worker, or TaskPool.

#### State Management Versions

ArkUI provides two versions of state management: V1 and V2.

1. V2 represents an enhanced iteration of V1, offering expanded functionality and increased flexibility through ongoing optimization.
2. For new applications, you are advised to adopt the V2 version directly.
3. For applications already using V1, there is no need to switch to V2 immediately if the features and performance of V1 already meet requirements.

#### State Management V1

State management V1 provides a diverse range of decorators for application development.

#### State Management V1 Decorators

ArkUI state management V1 provides a diverse array of decorators. You can use these decorators to observe state variables changes within a component or globally and pass the changes between different component levels (for example, between parent and child components or grandparent and grandchild components). According to the scope of the state variable, decorators can be roughly classified into the following types:

- Component-level decorators: manage state within a component tree (single page), observing variable changes inside individual components or across different component levels.
- Application-level decorators: manage global application state across different pages or even different UIAbilities.

By data flow patterns and synchronization types, decorators can be categorized into read-only (one-way data flow) and mutable (two-way synchronization).

The following figure illustrates the decorators. For details, see [Component State Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-component-state-management) and [Application State Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-application-state-management). You can use these decorators to implement linkage between data and the UI.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/yJCuUvh5RYuxZ3wxyLm7ow/en-us_image_0000002828548657.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=9982012C8F9AE7C3A835968DC684484EEDFC15AAA5F984ED7103E18E65233AFE)

In the preceding figure, the decorators in the **Components** area are used for component-level state management, while others are used for application-level state management. Specifically, you can use [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink) or [@LocalStorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstoragelink) to implement two-way synchronization for the application and component state, and [@StorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storageprop) or [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) to implement one-way synchronization.

[Component State Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-component-state-management), that is, state management at the component level in the figure.

- [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state): An @State decorated variable holds the state of the owning component. It can be the source of one- or two-way synchronization with child components. When the variable changes, the dependent component will be updated.
- [@Prop](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-prop): An @Prop decorated variable can create one-way synchronization with a variable of its parent component. @Prop decorated variables are mutable, but changes are not synchronized to the parent component.
- [@Link](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-link): An @Link decorated variable creates two-way synchronization with a variable of its parent component. When the @Link decorated variable has its value changed, its source is updated as well; when the source updates, the @Link decorated variable will do as well.
- [@Provide/@Consume](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-provide-and-consume): Variables decorated by @Provide/@Consume are used for data synchronization across component levels. The components can be bound to the variables through aliases or property names. Data does not need to be passed through the named parameter mechanism.
- [@Observed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink): @Observed is a class decorator. You can use it to decorate the class that has multiple levels of nested objects or arrays to be observed. Note that @Observed must be used with @ObjectLink for two-way synchronization or with @Prop for one-way synchronization.
- [@ObjectLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink): An @ObjectLink decorated variable is used with an @Observed decorated class of the parent component for two-way data synchronization. It is applicable in scenarios involving multiple levels of nested objects or arrays in the class.

Only [@Observed/@ObjectLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-observed-and-objectlink) can be used to observe changes of nested properties. Other decorators can be used to observe top-level property changes. For details, see the "Observed Changes and Behavior" part in each decorator section.

[Application State Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-application-state-management), that is, state management at the application level in the figure.

- [AppStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage): a special [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) singleton instance. It is an application-wide database bound to the application process and can be linked to components through the [@StorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storageprop) and [@StorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-appstorage#storagelink) decorators.
- AppStorage is the hub for application state. Data that needs to interact with components (UI) is stored in AppStorage, including [PersistentStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-persiststorage) and [environment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-environment) variables. The UI accesses the data through the decorators or APIs provided by AppStorage.
- LocalStorage: an in-memory "database" for the application state declared by the application and typically used to share state across pages. It can be linked to the UI through the [@LocalStorageProp](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstorageprop) and [@LocalStorageLink](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage#localstoragelink) decorators.

#### Other Features in State Management V1

[@Watch decorator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-watch): listens for the changes of state variables.

[$$ operator](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-two-way-sync): creates two-way binding between TypeScript variables and built-in component states.

#### State Management V2

State management V2 builds on V1 by introducing new features, such as deep observation and property-level update.

#### State Management V1 Limitations and V2 Enhancements

State management V1 uses a proxy-based observation mechanism, where a proxy wrapper is created for each state variable. This approach has inherent constraints:

- State variables cannot exist independently of the UI. Changes in one view are not automatically synchronized to other views sharing the same data.
- Only changes to top-level object properties can be detected; deep observation and listening are unsupported.
- Redundant re-renders exist in scenarios where nested object properties or array elements are changed.
- Decorator usage is restrictive. The input and output of state variables are not specified in components, complicating componentization design.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/__dZsv8NRnaghYBac7CYgw/en-us_image_0000002828668583.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=8534CC24AF17285A62A76FD8F7BBD31E39B6E94E98774DB547007DD8D6030393)

State management V2 adopts direct data observation, making the data itself observable. Changes to data automatically trigger view re-renders. Compared with state management V1, state management V2 offers the following advantages:

- State variables are independent of the UI. Data changes automatically trigger updates to associated views.
- Deep observation and listening of objects are supported, with no performance impact.
- Objects support property-level updates, and arrays support element-level updates.
- Decorators are more user-friendly and scalable. Input and output are specified in components, which facilitates componentization.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/jUdCbzHHRB6hYIPeFPEpLA/en-us_image_0000002800268700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130417Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CAA5C579157429BA7972DB6263F1A80870A91C23530A1DCF7802B11F6E837EA)

#### State Management V2 Decorators

State management of V2 provides a new set of decorators.

- [@ObservedV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace): @ObservedV2 allows for deep observation on the decorated classes. @ObservedV2 and @Trace are used in pairs to enable deep observation of properties in a class.
- [@Trace](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-observedv2-and-trace): @Trace is used to decorate a property in an @ObservedV2 class, enabling the property to be observed.
- [@ComponentV2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#componentv2): @ComponentV2 decorated structs can use new decorators. @Local, @Param, @Event, @Once, @Monitor, @Provider and @Consumer.
- [@Local](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local): An @Local decorated variable is internal state of the component and cannot be initialized externally.
- [@Param](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-param): An @Param decorated variable is used as the input of the component and can be initialized and synchronized externally.
- [@Once](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-once): An @Once decorated variable is synchronized only once during initialization and must be used together with @Param.
- [@Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-event): An @Event decorated method, as component output, can be used to affect variables in the parent component.
- [@Monitor](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-monitor): @Monitor is used in custom components decorated with @ComponentV2 or classes decorated with @ObservedV2 to implement deep observation on state variables.
- [@Provider and @Consumer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-provider-and-consumer): used for two-way synchronization across component levels.
- [@Computed](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-computed): An @Computed decorated method is a computed property, for which computation is performed only once when the value changes. It is mainly used to solve the performance problem caused by repeated computation when the UI reuses the property multiple times.
- [!! Syntax](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-binding): The **!!** syntax is syntax sugar used for two-way binding.

#### Capability Comparison Between State Management V1 and V2

| V1 Capability | V2 Capability | Description |
| --- | --- | --- |
| @Observed | @ObservedV2 | Both mark an object as observable, but with key differences: @Observed is used to observe the top-level properties and requires @ObjectLink to take effect. @ObservedV2 does not have the observation capability. It only marks a class as observable. To observe the class properties, use it together with @Trace. |
| @Track | @Trace | @Track enables precise observation and can be used independently of @Observed. Without it, precise observation of class properties is unavailable. @Trace in V2 similarly enables precise tracking of decorated properties. |
| @Component | @ComponentV2 | @Component is the decorator for custom components in V1. @ComponentV2 is the decorator for custom components in V2. |
| @State | @Local (no external initialization) @Param and @Once (one-time external initialization) | Both @State and @Local can work as data sources. The difference is that @State can be initialized through external input, but @Local cannot. |
| @Prop | @Param | @Prop and @Param both represent parameters for custom components. For complex input types, @Prop uses deep copying, while @Param uses references. |
| @Link | @Param@Event | @Link is a framework-encapsulated implementation of two-way synchronization. In V2, you can implement two-way synchronization manually using @Param and @Event. |
| @ObjectLink | @Param | Compatible. @ObjectLink requires initialization with an instance of the @Observed decorated class, while @Param has no such constraint. |
| @Provide | @Provider | Compatible. |
| @Consume | @Consumer | Compatible. |
| @Watch | @Monitor | @Watch is used to listen for the changes of state variables and their top-level properties in V1. Observable changes trigger @Watch events. @Monitor is used to listen for the changes of state variables in V2. Used together with @Trace, it enables deep listening. If a state variable changes multiple times in one event, the final result is used to determine whether to trigger the @Monitor event. |
| LocalStorage | Global @ObservedV2 and @Trace | Compatible. |
| AppStorage | AppStorageV2 | Compatible. |
| Environment | Direct ability API calls | **Environment** for obtaining environment variables is coupled with AppStorage. V2 removes AppStorage dependency, enabling direct ability API calls for obtaining environment variables. |
| PersistentStorage | PersistenceV2 | PersistentStorage's persistence capability is coupled with AppStorage, while PersistenceV2 can be used independently. |
| Custom component lifecycle | Custom component lifecycle | Both are supported. Example: [aboutToAppear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoappear), [onDidBuild](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#ondidbuild12), and [aboutToDisappear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttodisappear) |
| Page lifecycle | Page lifecycle | Both are supported. Example: [onPageShow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onpageshow), [onPageHide](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onpagehide), and [onBackPress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onbackpress) |
| @Reusable | @ReusableV2 | Component reuse, including [aboutToReuse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttoreuse10) and [aboutToRecycle](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#abouttorecycle10) |
| $$ | !! | Two-way binding. For V2, you are advised to use **!!** to implement a two-way binding. |
| @CustomDialog | [openCustomDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-promptaction#opencustomdialog12) | Custom dialog box. For V2, you are advised to use **openCustomDialog** to implement a custom dialog box. |
| WithTheme | WithTheme | Theme, used to set custom theme styles for partial application pages, including [onWillApplyTheme](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-custom-component-lifecycle#onwillapplytheme12). Since API version 18, this API is supported in V2 components. |
| Built-in UI component library | Built-in UI component library | Built-in UI component libraries for their respective state management versions. Built-in UI components that work with V1 include the following: [Dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialog), [ProgressButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbutton), and [SegmentButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbutton). New V2-optimized components are available since API version 18, including [DialogV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-dialogv2), [ProgressButtonV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-progressbuttonv2), and [SegmentButtonV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-segmentbuttonv2). |
| animateTo | Partial support | When **animateTo** is used in V2, exceptions may occur under certain scenarios. For details, see [Using animateTo Failed in State Management V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-local#using-animateto-failed-in-state-management-v2). |

For details about how to migrate applications from V1 to V2, see [V1 to V2 Migration Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-v1-v2-migration). For details about the mixed use of V1 and V2, see [Mixed Use of State Management V1 and V2](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/v1v2-mixing)..
