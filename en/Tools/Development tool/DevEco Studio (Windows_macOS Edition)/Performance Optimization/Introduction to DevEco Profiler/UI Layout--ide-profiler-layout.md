---
title: "UI Layout"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-layout
fileName: ide-profiler-layout
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Introduction to DevEco Profiler"
updated: "2026-12-03 06:50:36"
---
# UI Layout

You can open DevEco Profiler in any of the following ways:

- DevEco Profiler supports profiling of apps running on real devices connected via USB or wireless networks, and does not support profiling of apps running on emulators.
- macOS 12 and later versions support DevEco Profiler.

- On the top menu bar of DevEco Studio, choose **View > Tool Windows > Profiler**.
- Click **Profiler** on the toolbar at the bottom or on the left side of DevEco Studio.
- Press Ctrl+Shift+A (double-press Shift on macOS) to enable the search feature and search for **Profiler**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/cPnb367zSMSmhiy5Vh3AuQ/en-us_image_0000002821743475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=C332434CD1E46EA0483F331561ACF12F8247524B345C9FD45037E8726338C2D0)

The UI of DevEco Profiler is divided into two areas:

① [Session area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-session): manages profiling sessions. This area provides the Realtime Monitor to help you identify problem scenarios and preliminarily demarcate the problem. In this area, you can select the target device, app, and process. The created analysis tasks are displayed in a list in the lower part.

A session is an independent and complete performance data unit, which is obtained through one-shot capture. Data in the same session can be associated with each other after being processed by the tool. Data in different sessions cannot be associated because they are collected in different time periods. Realtime Monitor is a session in essence, which is created by the real-time monitoring scenario template. When collecting data in a session, ensure that the scenario is completely reproduced before ending the capture.

The session area also provides scenario-specific analysis task types, such as Frame and Launch, to help you collect and display more detailed data. The collected data reflects the app running status in the corresponding scenario.

② [Data area](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-data): displays performance data in a visualized manner. The data area contains the toolbar, timeline, lanes, and details, and displays tuning details in lanes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/tc-OpmtVS2yFtY_fmpW-eA/en-us_image_0000002793023532.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=2378FEF0EF61CBC99FA2E25F0740098CF7811229236538947B8FD8FF4ADC3480)
