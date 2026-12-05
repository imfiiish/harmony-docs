---
title: "Live View Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-liveviewkit-6101
fileName: js-apidiff-liveviewkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Live View Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: liveViewManager; API declaration: function startLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference: function startLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: function stopLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; Difference: function stopLiveViewByTrigger(liveView: LiveView, trigger: Trigger): Promise<LiveViewResult>; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: function isGeofenceTriggerEnabled(): Promise<boolean>; Difference: function isGeofenceTriggerEnabled(): Promise<boolean>; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: export interface Trigger Difference: export interface Trigger | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Trigger; API declaration: type: TriggerType; Difference: type: TriggerType; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Trigger; API declaration: condition: Geofence; Difference: condition: Geofence; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Trigger; API declaration: displayTime?: number; Difference: displayTime?: number; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: export interface Geofence Difference: export interface Geofence | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: coordinateSystemType: CoordinateSystemType; Difference: coordinateSystemType: CoordinateSystemType; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: longitude: number; Difference: longitude: number; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: latitude: number; Difference: latitude: number; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: radius: number; Difference: radius: number; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: monitorEvent: MonitorEvent; Difference: monitorEvent: MonitorEvent; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: Geofence; API declaration: delayTime?: number; Difference: delayTime?: number; | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: export enum TriggerType Difference: export enum TriggerType | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: TriggerType; API declaration: TRIGGER_TYPE_GEOFENCE = 1 Difference: TRIGGER_TYPE_GEOFENCE = 1 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: export enum CoordinateSystemType Difference: export enum CoordinateSystemType | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: CoordinateSystemType; API declaration: COORDINATE_TYPE_WGS84 = 1 Difference: COORDINATE_TYPE_WGS84 = 1 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: CoordinateSystemType; API declaration: COORDINATE_TYPE_GCJ02 = 2 Difference: COORDINATE_TYPE_GCJ02 = 2 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: liveViewManager; API declaration: export enum MonitorEvent Difference: export enum MonitorEvent | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: MonitorEvent; API declaration: MONITOR_TYPE_ENTRY = 1 Difference: MONITOR_TYPE_ENTRY = 1 | api/@hms.core.liveview.liveViewManager.d.ts |
| API added | NA | Class Name: MonitorEvent; API declaration: MONITOR_TYPE_LEAVE = 2 Difference: MONITOR_TYPE_LEAVE = 2 | api/@hms.core.liveview.liveViewManager.d.ts |
