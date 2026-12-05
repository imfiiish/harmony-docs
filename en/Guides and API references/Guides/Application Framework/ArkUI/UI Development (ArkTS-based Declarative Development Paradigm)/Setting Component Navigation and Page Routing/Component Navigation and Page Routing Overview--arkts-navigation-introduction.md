---
title: "Component Navigation and Page Routing Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-introduction
fileName: arkts-navigation-introduction
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting Component Navigation and Page Routing"
updated: "2026-12-02 11:50:10"
---
# Component Navigation and Page Routing Overview

A page serves as a visual interaction unit composed of layouts, components, and interaction logic. It encapsulates specific functional logic and information presentation, forming the core interface medium for user-application interaction. A complete application typically consists of multiple pages. Both [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) and [@ohos.router](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router) provide the ability to navigate between pages within the application.

- In the NavDestination framework, a page is carried by the NavDestination component and refers to the content contained in a NavDestination component.
- In the @ohos.router framework, a page refers to a custom component decorated with the @Entry decorator.

Compared [with@ohos.router](mailto:with@ohos.router), the **Navigation** framework embeds pages within **Navigation** components for navigation, offering enhanced multi-device adaptation capabilities, more flexible page stack management, and richer animation effects and lifecycle support. Therefore, to deliver a better user experience, prioritize the **Navigation** component for implementing both page navigation and intra-component navigation whenever possible.

#### Architecture Differences

In the ArkUI component tree hierarchy, pages that were originally managed by the **Router** module are located beneath the stage management node of the page stack. **Navigation**, as a navigation container component, can be mounted under a single page node and can also be stacked and nested. **Navigation** manages the title bar, toolbar, and content area, an area designed to display the content of custom pages and allowing for page routing. The design of **Navigation** has the following advantages:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/WDrQzg3NSqqTX9Jj8jQfaw/en-us_image_0000002800108960.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=29E131FD51670E09E148CE9521308BE91E57C57A7E74944BE406D0B845701855)

1. Explicitly distinguishes the title bar, content area, and toolbar in the API for enhanced management and UX animation flexibility.
2. Explicitly provides a routing container, allowing you to decide its location, which can be in a modal, sheet, or dialog box.
3. Integrates UX design and one-time development for multi-device deployment capabilities, with default capabilities for unified title display, page switching, and single or double column adaptation.
4. Enables flexible page configuration by allowing you to determine the relationship between page aliases and UI through [UIBuilder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).
5. Transforms page transition animations into component property animations, offering a wider and more flexible range of transition effects.
6. Exposes the page stack object, which you can inherit to better manage page display.

#### Capability Comparison

| Scenario | Navigation | Router |
| --- | --- | --- |
| One-time development for multi-device deployment | Supported (The Auto mode is provided to automatically adapt to single- or double-column layout.) | Not supported |
| Navigation to a specific page | [pushPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpath10) & [pushDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushdestination11) | [pushUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushurl) & [pushNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#pushnamedroute) |
| Navigation to a page within an HSP | Supported | Supported |
| Navigation to a page within a HAR | Supported | Supported |
| Passing parameters during navigation | Supported | Supported |
| Obtaining parameters of a specific page | Supported | Not supported |
| Type of parameters passed | Passed as an object | Passed as an object; method variables not supported within the object |
| Navigation result callback | Supported | Supported |
| Navigation to a singleton page | Supported | Supported |
| Return to a previous page | Supported | Supported |
| Passing parameters on returning to a previous page | Supported | Supported |
| Returning to a specific route | Supported | Supported |
| Dialog box for returning to a previous page | Supported, implemented through route interception | [showAlertBeforeBackPage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#showalertbeforebackpage) |
| Route replacement | [replacePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepath11) & [replacePathByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepathbyname11) | [replaceUrl](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replaceurl) & [replaceNamedRoute](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#replacenamedroute) |
| Clearing the navigation stack | [clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#clear10) | [clear](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#clear) |
| Removing specific routes from the navigation stack | [removeByIndexes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#removebyindexes11) & [removeByName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#removebyname11) | Not supported |
| Transition animation | Supported | Supported |
| Custom transition animation | Supported | Supported, with limited animation types |
| Disabling transition animation | Supported, with global or one-time settings | Supported, with the duration of the [pageTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-page-transition-animation) method set to **0**. |
| Shared element animation with **geometryTransition** | Supported through sharing between **NavDestination** components | Not supported |
| Listening for page lifecycle | [UIObserver.on('navDestinationUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onnavdestinationupdate11) | [UIObserver.on('routerPageUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uiobserver#onrouterpageupdate11) |
| Obtaining a page stack object | Supported | Not supported |
| Route Interception | Supports route interception through [setInterception](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#setinterception12). | Not supported |
| Route stack information query | Supported | [getState()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-router#getstate) |
| Move operations on the navigation stack | [moveToTop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#movetotop10) & [moveIndexToTop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#moveindextotop10) | Not supported |
| Immersive pages | Supported | Not supported; requires window configuration |
| Setting the title bar and toolbar | Supported | Not supported |
| Modal nested routing | Supported | Not supported |
