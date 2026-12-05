---
title: "Low-Power Suggestions for Layer Composition in Video Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-video-layer
fileName: bpta-video-layer
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:28"
---
# Low-Power Suggestions for Layer Composition in Video Scenarios

#### Suggestions

- Layers can be composited by hardware or GPU. Hardware composition consumes over 20 mA less power than GPU composition. Excessive layers increase composition load. If it exceeds the hardware composition capability, the system falls back to GPU composition, increasing power consumption. Therefore, apps should control layer count to avoid GPU composition.
- Layer count limits
  - Without bullet comments: Third-party apps should use ≤2 layers.
  - With bullet comments: Third-party apps should use ≤3 layers.

#### How to Develop

When an app uses a **XComponent**, the surface mode and texture mode are available. In surface mode, an **XComponent** creates an independent layer **surface**. The number of **XComponent** to use varies according to the playback scenarios. For full-screen video playback without bullet comments, it is required that no more than two **XComponents** be used in surface mode. For full-screen video playback with bullet comments, the surface mode allows the use of no more than three **XComponents** on one screen because bullet comments require an additional surface layer for rendering.

```
XComponent({ id: 'XComponentId', type: 'surface', libraryname: 'entry' })
  .width(360)
  .height(360)
```

#### Debugging and Verification

The command for capturing layer information is **hdc shell hidumper -s 10 -a allInfo**. Check **surface** in **LayerInfo** to obtain the number of layers.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/BtU_FYtHSNi9KmPbWMlnVw/en-us_image_0000002823965663.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=8082B011147861E9B853BB8632E15484E213255E5956DBB3895EA04EA54E3574)

The preceding figure shows a video scenario without on-screen comments. There are four layers, including two system layers (**RCDTopSurfaceNode** and **RCDBottomSurfaceNode**) and two third-party app layers, which meet the requirements of third-party apps.
