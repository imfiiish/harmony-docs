---
title: "Power Consumption Detection in Running State"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-power-consumption-runtime-analysis
fileName: bpta-power-consumption-runtime-analysis
lang: en
section: "Best practices > Application Quality > Power Consumption  > Detecting Application Power Consumption"
updated: "2026-11-23 13:53:16"
---
# Power Consumption Detection in Running State

Running-state power consumption detection is mainly based on [HiAppEvent event subscription](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent). HiAppEvent is a module that provides event logging for applications to log the fault, statistical, security, and user behavior events reported during running. Based on event information, you will be able to analyze your application running performance.

For details about the detection capabilities, see [Power Consumption Detection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-detection).

Running-state power consumption detection supports subscription of [CPU high load events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/high-cpu-load-event) and [24-hour power consumption component statistics events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/24-hour-battery-usage-event) through HiAppEvent.
