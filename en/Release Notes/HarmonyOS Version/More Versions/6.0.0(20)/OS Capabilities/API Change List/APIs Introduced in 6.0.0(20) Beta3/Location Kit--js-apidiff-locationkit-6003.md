---
title: "Location Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-locationkit-6003
fileName: js-apidiff-locationkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Location Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: geoLocationManager; API declaration: function addBeaconFence(fenceRequest: BeaconFenceRequest): Promise<number>; Difference: function addBeaconFence(fenceRequest: BeaconFenceRequest): Promise<number>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: function removeBeaconFence(beaconFence?: BeaconFence): Promise<void>; Difference: function removeBeaconFence(beaconFence?: BeaconFence): Promise<void>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: function isBeaconFenceSupported(): boolean; Difference: function isBeaconFenceSupported(): boolean; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export interface BeaconManufactureData Difference: export interface BeaconManufactureData | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconManufactureData; API declaration: manufactureId: number; Difference: manufactureId: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconManufactureData; API declaration: manufactureData: ArrayBuffer; Difference: manufactureData: ArrayBuffer; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconManufactureData; API declaration: manufactureDataMask: ArrayBuffer; Difference: manufactureDataMask: ArrayBuffer; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export interface BeaconFence Difference: export interface BeaconFence | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFence; API declaration: identifier: string; Difference: identifier: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFence; API declaration: beaconFenceInfoType: BeaconFenceInfoType; Difference: beaconFenceInfoType: BeaconFenceInfoType; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFence; API declaration: manufactureData?: BeaconManufactureData; Difference: manufactureData?: BeaconManufactureData; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export interface BeaconFenceRequest Difference: export interface BeaconFenceRequest | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFenceRequest; API declaration: beacon: BeaconFence; Difference: beacon: BeaconFence; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFenceRequest; API declaration: transitionCallback?: Callback<GeofenceTransition>; Difference: transitionCallback?: Callback<GeofenceTransition>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFenceRequest; API declaration: fenceExtensionAbilityName?: string; Difference: fenceExtensionAbilityName?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export enum BeaconFenceInfoType Difference: export enum BeaconFenceInfoType | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: BeaconFenceInfoType; API declaration: BEACON_MANUFACTURE_DATA = 1 Difference: BEACON_MANUFACTURE_DATA = 1 | api/@ohos.geoLocationManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: GeofenceTransition; API declaration: beaconFence?: BeaconFence; Difference: beaconFence?: BeaconFence; | api/@ohos.geoLocationManager.d.ts |
