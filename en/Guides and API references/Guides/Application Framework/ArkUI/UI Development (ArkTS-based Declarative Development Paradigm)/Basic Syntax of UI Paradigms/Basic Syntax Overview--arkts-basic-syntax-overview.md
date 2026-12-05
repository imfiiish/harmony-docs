---
title: "Basic Syntax Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-basic-syntax-overview
fileName: arkts-basic-syntax-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Basic Syntax of UI Paradigms"
updated: "2026-12-02 11:50:09"
---
# Basic Syntax Overview

With a basic understanding of the ArkTS language, let's examine its structural composition through a practical example.

The following demonstration shows a text element that changes from **Hello World** to **Hello ArkUI** when a button is clicked.

**Figure 1** Example

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/rp0ZV0HpTbSOBd2-kIChbA/en-us_image_0000002828548589.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=B05CF7C444751FCB47CD89592D8A24B26600516CB0E3E9FE1988EAA7FEC01F5B)

In this example, the basic composition of ArkTS is as follows.

**Figure 2** Basic composition of ArkTS

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/5LOX_2ZMSHi_GR9iYbDc5w/en-us_image_0000002828668515.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EB66D12092C9D6E7B842994E223E1BDF47F9FCB729AD68A852E4BEB3FBED88D)

Custom variables must not share names with universal attributes or events.

- [UI decorators](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-decorator-overview): used to decorate classes, structs, methods, and variables, giving them special meanings. In the example above, @Entry, @Component, and @State are all decorators. [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component) indicates a custom component, [@Entry](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#entry) indicates that the custom component serves as the entry component, and [@State](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state) indicates a state variable within the component, where changes to the state variable trigger UI refresh.
- [UI description](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-declarative-ui-description): declarative description of the UI structure, such as the code block of **build()**.
- [Custom component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components): reusable UI unit that can be used with other components, such as the **struct Hello** decorated by @Component.
- Built-in component: default basic or container component preset in ArkTS, which can be directly invoked, such as **Column**, **Text**, **Divider**, and **Button** components in the sample code.
- [Attribute method](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-attributes): chainable method for configuring a component attribute, such as **fontSize()**, **width()**, **height()**, and **backgroundColor()**.
- [Event method](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-component-general-events): chainable method for defining interaction logic, for example, **onClick()** for the **Button** component.

ArkTS introduces several advanced syntax features designed to improve developer productivity and code maintainability.

- [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder)/[@BuilderParam](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builderparam): specialized mechanism for encapsulating UI descriptions, enabling fine-grained reuse of UI descriptions.
- [@Extend](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-extend)/[@Styles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-style): decorator that extends built-in components and encapsulates attribute styles to combine built-in components more flexibly.
- [stateStyles](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-statestyles): feature that implements polymorphic styles that dynamically adapt to a component's internal state.
