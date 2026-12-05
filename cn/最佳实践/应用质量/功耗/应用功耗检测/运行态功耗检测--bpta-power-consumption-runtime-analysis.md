---
title: "运行态功耗检测"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-power-consumption-runtime-analysis
fileName: bpta-power-consumption-runtime-analysis
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗检测"
updated: "2026-11-30 08:03:16"
---
# 运行态功耗检测

运行态功耗检测主要基于[事件订阅](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/hiappevent)，这是一种系统层面为应用开发者提供的事件打点机制，用于帮助应用记录运行过程中发生的故障信息、统计信息、安全信息及用户行为信息，支持开发者分析应用的运行状况。

详细检测能力介绍可参考[功耗检测](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/power-detection)文档。

运行态功耗检测支持通过HiAppEvent订阅[CPU高负载事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/high-cpu-load-event)和[24h功耗器件分解统计事件](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/24-hour-battery-usage-event)。
