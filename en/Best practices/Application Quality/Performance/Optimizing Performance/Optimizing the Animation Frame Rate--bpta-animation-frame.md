---
title: "Optimizing the Animation Frame Rate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-animation-frame
fileName: bpta-animation-frame
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:53"
---
# Optimizing the Animation Frame Rate

Animation is crucial to application development. It can improve user experience, convey information, guide user operations, improve application quality, and increase visual attractiveness. The performance of animation is also critical. It can be optimized from property update and layout to minimize redundant refresh. These optimization methods can improve the animation frame rate and reduce application stuttering, thus improving performance and user experience.

#### Using System Animation APIs

In HarmonyOS application development, animation can be designed by using custom animation or system-provided animation APIs. The system-provided animation APIs are elaborately designed and optimized. By using them, smooth animation effects can be achieved for different devices, reducing the frame loss rate and frame freezing.

#### Using Graphic Transformation Properties to Change Components

By adjusting graphic transformation properties of components instead of directly modifying the layout properties of components, you can reduce unnecessary layout calculation and re-rendering operations, thereby reducing the frame loss rate and improving the smoothness and response speed.

#### Using animateTo Properly

- Each call for animateTo triggers a property change, which increases layout calculation and drawing overhead and reducing performance. If multiple properties require the same animation parameters, you are advised to use the same animation closure.
- When multiple animation operations need to be performed, updating the state variables in a unified manner can avoid unnecessary state update and repeated rendering, thereby reducing performance overheads. If there are state updates of multiple animateTo, dirty nodes will need to be updated before the next animateTo is executed, which may cause redundant updates. Therefore, you need to update the state variables for multiple animateTo calls in a unified manner.

#### Using renderGroup to Cache Animation Effects

When there are a large number of components with animation effects on a page, [use renderGroup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animation-usage-guide#using-rendergroup) to minimize frame freezing and improve animation performance. After **renderGroup** is enabled, the component is drawn off-screen and cached during its first drawing. When the same component is redrawn, the cached data is preferentially used, reducing the drawing load and optimizing the rendering performance.
