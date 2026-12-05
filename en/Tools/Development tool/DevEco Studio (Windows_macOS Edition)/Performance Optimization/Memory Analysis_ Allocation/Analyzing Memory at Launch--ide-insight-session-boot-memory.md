---
title: "Analyzing Memory at Launch"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-boot-memory
fileName: ide-insight-session-boot-memory
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Memory Analysis: Allocation"
updated: "2026-12-03 06:50:58"
---
# Analyzing Memory at Launch

The memory usage of apps/atomic services during startup is a concern for profiling. To optimize the memory usage during the startup, you can use the allocation analysis task.

The way DevEco Profiler handles an analysis task depends on the running state of the target app:

- If you select an app that is not started yet, DevEco Profiler automatically starts the app to capture data when the task starts. After the capture is complete, the task enters the parsing phase.
- If a running app is selected, when the analysis task starts, DevEco Profiler stops the app and then starts it again to capture data. After the capture is complete, the task enters the parsing phase.

To start an allocation analysis task, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/0f6DiPLHTNG0yJZ1j_d2zw/en-us_image_0000002793022670.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F5A1E6A3FA08F5F15F085BAEE373F2975B076C6AF8DB23B6C81D6470A24AB7B) next to the task in the task list.

After the analysis is complete, the data types displayed and processing methods used are consistent, regardless of the app's initial state (running or not). For details, see [Overview](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-memory) and [Filtering Memory Analysis Data](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-insight-session-allocations-data-filtering).
