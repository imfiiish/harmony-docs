---
title: "Optimizing Component Rendering"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-pptimized-component-drawing
fileName: bpta-pptimized-component-drawing
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:52"
---
# Optimizing Component Rendering

The application startup performance is subject to the number of nodes and attributes of the FrameNode tree. You are advised to optimize UI components in the following ways:

#### Avoiding Time-Consuming Operations Throughout the Lifecycle of a Custom Component

**Figure 1**Lifecycle of a custom component

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/4wgejmI5QDSY5dzwCore9A/en-us_image_0000002823965081.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB614D6BB696B9AF7CBC5F7386CFECB193D2011DEAF5C4CC57271911BFD4E1E0)

The preceding figure shows the lifecycle of a custom component. After a custom component is created, call the lifecycle callback **aboutToAppear()** before executing the **build** function. In this case, performing time-consuming operations will block the UI rendering, increasing the load of the UI main thread. Therefore, avoid time-consuming operations during the lifecycle of a custom component. For details, see [Custom Component Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-custom-components-lifecycle). For details about optimization cases, see [Avoiding Time-Consuming Operations During the Lifecycle of a Custom Component](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ui-component-performance-optimization#section18755173594714).

#### Registering Component Properties on Demand

During application UI development, you need to set properties for each component and process logic such as UI style and behavior. When multiple properties are set for a single component and the component is frequently used in the application, the settings greatly affect the application performance. For details about optimization cases, see [Registering Component Properties on Demand](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-ui-component-performance-optimization#section14178121175019).

#### Reducing Layout Calculation

If the width and height of a component do not need to be adaptive, you are advised to specify the width and height of the component in the UI description. If the size of the container outside the component changes (for example, in the drag and resizing scenarios), and the width and height of the component are fixed, this component will theoretically skip the **Measure** phase during layout. The corresponding size information has been stored on the node. For components with extensive content, this avoids the need for overall calculation, leading to significant performance improvement. For details, see [Reducing Layout Calculation by Using Layout Boundaries](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-optimization-guidance#reducing-layout-calculation-by-using-layout-boundaries) and [Specifying the Width and Height of the List Component in the Scroll Nested List Scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-optimization-guidance#specifying-the-width-and-height-of-the-list-component-in-the-scroll-nested-list-scenario).
