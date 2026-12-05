---
title: "Wear Engine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-wearengine-6112
fileName: js-apidiff-wearengine-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:11"
---
# Wear Engine

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: MonitorClient; API declaration: queryStatus(deviceRandomId: string, item: MonitorItem): Promise<MonitorData>; Difference: NA | Class Name: MonitorClient; API declaration: queryStatus(deviceRandomId: string, item: MonitorItem): Promise<MonitorData>; Difference: 801 | api/@hms.health.wearEngine.d.ts |
| Error code added | Class Name: MonitorClient; API declaration: subscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; Difference: NA | Class Name: MonitorClient; API declaration: subscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; Difference: 801 | api/@hms.health.wearEngine.d.ts |
| Error code added | Class Name: MonitorClient; API declaration: unsubscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; Difference: NA | Class Name: MonitorClient; API declaration: unsubscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; Difference: 801 | api/@hms.health.wearEngine.d.ts |
