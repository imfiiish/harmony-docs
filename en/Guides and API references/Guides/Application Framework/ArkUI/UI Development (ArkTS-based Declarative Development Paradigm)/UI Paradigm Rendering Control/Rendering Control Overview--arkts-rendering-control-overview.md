---
title: "Rendering Control Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-overview
fileName: arkts-rendering-control-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > UI Paradigm Rendering Control"
updated: "2026-12-02 11:50:09"
---
# Rendering Control Overview

ArkUI leverages two primary approaches for building UIs: the [build()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#build) function of [custom components](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components) and declarative UI description statements in the [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder) decorator. In declarative description statements, you can use rendering control statements along with built-in components to accelerate UI construction. These rendering control statements include conditional rendering statements that control component visibility and loop statements that quickly generate components based on array data.

#### Basic Concepts

| Term | Description |
| --- | --- |
| Conditional rendering | Determines whether to render a specified UI component based on the given conditions. |
| Rendering of repeated content | Renders a series of similar UI components based on the given data source. |
| Conditional rendering statement | [if-else](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-ifelse) |
| Loop statement | [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach), [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach), and [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-rendering-control-repeat) |
| Scrollable container component | [List](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list), [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid), [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper), and [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow) |
| Preload area | The area adjacent to the visible area of the container component in lazy loading mode. The child components in this area are created and laid out in advance when the system is idle. The size of this area is determined by the **cachedCount** attribute of the container component. Take the **List** component as an example. After the [cachedCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#cachedcount) attribute is set, a specified number of [ListItem](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem) components are preloaded and laid out in the upper and lower areas outside the visible area. The default value of **cachedCount** is equal to the number of nodes in the visible area. |

#### Full Loading and Lazy Loading

There are two modes to repeatedly render array data: full loading and lazy loading (used with the scrollable container components).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5f/v3/OmiOYmalQFi2lO29YV6cgQ/en-us_image_0000002800268856.png?HW-CC-KV=V1&HW-CC-Date=20261205T130418Z&HW-CC-Expire=31536000000&HW-CC-Sign=72730B6E54DEA560039474A6098D76C8B2A045F9258E849BEC1B4515FF67FB4F)

When full loading mode is used, all child component nodes are mounted to the UI tree at a time in the composition phase, and all child components are drawn in the subsequent rendering phase. For a long list, loading all nodes will cause page freezing and high memory usage. Especially when the list data is frequently refreshed, the page usage experience is greatly affected. The initial loading takes a long time, but the performance is good when user scrolls the page. This mode is suitable for scenarios with a small amount of data.

In contrast, only the child component nodes in the list visible area and preload area are loaded in lazy loading mode. The scrollable container component obtains the index range of the components to be constructed, creates the required nodes, and calculates the layout. When the list is scrolled or data is updated, the index range is refreshed again. The performance of the initial loading is improved. However, the performance deteriorates when nodes are created during scrolling.

You should select a proper rendering mode based on the actual service. If the length of the data list is fixed and is less than a certain value (depending on the number of child components displayed in the container component), you can use the full loading mode. In other scenarios, lazy loading is recommended for rendering list data.

The ArkUI framework provides the [ForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-foreach) component for full loading and [LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-lazyforeach) component for lazy loading. In addition, the [Repeat](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-new-rendering-control-repeat) component can be used in both rendering modes and supports component reuse by default.

| Component | Lazy Loading Supported | Component Reuse Supported | Recommended Usage Scenarios |
| --- | --- | --- | --- |
| ForEach | × | × | Short list with a small number of data records. |
| LazyForEach | √ | × | Long list or grid where a large amount of data needs to be scrolled through. |
| Repeat | √ | √ | Long list or grid where a large amount of data needs to be scrolled through. **Repeat**'s reuse capability helps optimize rendering performance. |

#### Best Practices

- Optimizing Performance Using LazyForEach
- Optimizing Frame Loss for Long List Loading
