---
title: "Performance Profiling Procedure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-profiler-process
fileName: ide-profiler-process
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Performance Optimization > Using DevEco Profiler"
updated: "2026-12-03 06:50:36"
---
# Performance Profiling Procedure

Your app may have performance issues if its running status cannot meet expectations. App performance optimization is a continuous process. During app development, you need to observe the app's runtime behavior to identify performance bottlenecks, locate performance issues with runtime data, fix the code after finding the root cause, and verify the effectiveness of optimization measures. Repeat the cycle until the app meets your performance metrics.

This procedure also applies to DevEco Profiler. When using DevEco Profiler, follow the procedure below:

1. Use Realtime Monitor to track resource usage and identify potential performance bottlenecks and hotspots, such as high CPU usage or unexpected memory usage increase.
2. Use deep recording to analyze detailed runtime data including function calls and memory objects, so as to pinpoint root causes of performance issues.
3. Optimize the code based on the analysis result.
4. Use Realtime Monitor again to check whether the usage of each resource meets the expectation, thereby verifying the effectiveness of the code modifications.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/kRInr3WtSo6vXSBLiW4CpQ/en-us_image_0000002793023540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130407Z&HW-CC-Expire=31536000000&HW-CC-Sign=5981E676650BFDDBAAC4A8CBF987B3975A970402441BD7B77690077307C9F21F)
