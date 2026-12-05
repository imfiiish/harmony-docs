---
title: "Detecting Frame Loss During Scrolling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-performance-sliding-frame-drop-detection
fileName: bpta-performance-sliding-frame-drop-detection
lang: en
section: "Best practices > Application Quality > Performance  > Performance Detection > Runtime-state Performance Detection"
updated: "2026-11-23 13:53:02"
---
# Detecting Frame Loss During Scrolling

Frame loss is particularly evident during scrolling: Smooth animations may become choppy. This is because the rendering time exceeds the time required for displaying the corresponding frame. As a result, the image pauses in one or more frames when moving, causing frame freezing.

#### Principles of Frame Loss

The graphics system uses the unified rendering mode. In the rendering process, the application responds to input events, such as screen touches, processes the events, and submits the processed events to Render Service. Render Service coordinates resources such as GPU to carry out the rendering tasks and presents the final images on the display. Throughout the entire process, both the application side and the Render Service side can encounter frame freezing, resulting in frame loss that end users can notice. If the main thread of an application or the single-frame drawing process in Render Service is blocked for a long time, the drawing cannot be completed on time, causing frame loss.

#### Detection of Frame Loss During Scrolling

Frame loss during scrolling are used to detect frame freezing during list scrolling. For details, refer to [Frame Drops Event During Scrolling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-event). You can use the **HiAppEvent** APIs to [subscribe to frame loss events during scrolling](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-watcher-scroll-jank-arkts). If frame freezing occurs during list scrolling, the system reports a fault event. You can use the maintenance and test information in the event to effectively locate the problem.
