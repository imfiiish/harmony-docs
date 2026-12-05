---
title: "Wear Engine"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-wearengine-6112
fileName: js-apidiff-wearengine-6112
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Release引入的API"
updated: "2026-11-30 09:44:19"
---
# Wear Engine

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：MonitorClient； API声明：queryStatus(deviceRandomId: string, item: MonitorItem): Promise<MonitorData>; 差异内容：NA | 类名：MonitorClient； API声明：queryStatus(deviceRandomId: string, item: MonitorItem): Promise<MonitorData>; 差异内容：801 | api/@hms.health.wearEngine.d.ts |
| 新增错误码 | 类名：MonitorClient； API声明：subscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; 差异内容：NA | 类名：MonitorClient； API声明：subscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; 差异内容：801 | api/@hms.health.wearEngine.d.ts |
| 新增错误码 | 类名：MonitorClient； API声明：unsubscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; 差异内容：NA | 类名：MonitorClient； API声明：unsubscribeEvent(deviceRandomId: string, type: MonitorEvent, callback: Callback<MonitorEventData>): Promise<void>; 差异内容：801 | api/@hms.health.wearEngine.d.ts |
