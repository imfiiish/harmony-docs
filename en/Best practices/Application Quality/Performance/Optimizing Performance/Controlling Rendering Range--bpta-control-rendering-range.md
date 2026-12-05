---
title: "Controlling Rendering Range"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-control-rendering-range
fileName: bpta-control-rendering-range
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:49"
---
# Controlling Rendering Range

During application development, controlling the UI rendering range can prevent frame freezing or frame loss.

#### Properly Controlling the Display and Hiding of Elements

It is common to control the display or hiding of elements. You can achieve this through the **Visibility.None** property or the **if** condition. The **if** condition controls component creation and layout, and the **visibility** property controls whether an element participates in layout rendering. Improper use may cause performance issues. For details, see [Properly Controlling the Display and Hiding of Elements](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-optimization-guidance#properly-controlling-the-display-and-hiding-of-elements).

#### LazyForEach

[LazyForEach](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-lazyforeach-optimization) is a lazy loading technology that loads data or resources only when necessary and creates components during each iteration. This technology is usually used in the scenarios characterized by large data volumes and reusable child components, such as [long lists](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-best-practices-long-list#section182645364229) and [waterfalls](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-waterflow-performance-optimization#section125201667329). Resource loading is triggered only when a user scrolls the page to the target position. This reduces the component loading time and improves application performance and ultimately user experience.

In addition, you can set **cachedCount** in **LazyForEach** to specify the number of items to cache. Once set, the **Item** component displayed on the screen, and the specified data records outside the viewpoint of the screen are cached in advance. For details, see [Caching List Items](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-best-practices-long-list).

#### Reusing Components

Component reuse reduces creation overhead with existing component nodes, thereby significantly improving UI thread responsiveness. Component reuse applies when the same custom component is destroyed or re-created. For example, in the [long list optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-best-practices-long-list#section36781044162218), [waterfall optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-waterflow-performance-optimization#section189041489339), and [Swiper component optimization](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-swiper_high_performance_development_guide#section10363132882518) scenarios, a large number of repeated layouts are created. Component reuse can greatly reduce the performance loss caused by frequent component creation and destruction. For details, see [Component Reuse](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-component_reuse).

#### Frame-based Rendering

During application development, the list structure on the page is complex, and each list item contains a large number of components. As a result, the nesting level is deep, the component load increases, and the drawing time increases. In this case, a large amount of data is loaded at a time when the list item is transitioned or the list is swiping. The frame-based rendering method divides the data loaded to a frame into multiple frames for loading. However, frame-based rendering requires you to calculate the amount of data to be loaded in each frame, which is complex. Therefore, this method is recommended only when necessary. For details, see [Frame-based Rendering in Heavy-load Scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-dispose-highly-loaded-component-render).
