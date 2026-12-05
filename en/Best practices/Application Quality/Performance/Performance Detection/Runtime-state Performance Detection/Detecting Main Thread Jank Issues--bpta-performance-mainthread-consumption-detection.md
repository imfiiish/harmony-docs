---
title: "Detecting Main Thread Jank Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-performance-mainthread-consumption-detection
fileName: bpta-performance-mainthread-consumption-detection
lang: en
section: "Best practices > Application Quality > Performance  > Performance Detection > Runtime-state Performance Detection"
updated: "2026-11-23 13:53:00"
---
# Detecting Main Thread Jank Issues

When the main thread of an application executes a time-consuming task, the user perceives the application freezing. However, if the freezing duration does not reach the freezing time limit, no error will be logged, which is inconvenient for you to locate the fault. To address this issue, the system provides the [task timeout detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/apptask-timeout-guidelines) mechanism to generate sampling call stack files or trace files, helping you locate and analyze the execution status of main thread tasks. You can use the **HiAppEvent** APIs to subscribe to [main thread jank events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/main-thread-jank-events) to obtain the maintenance and testing information.
