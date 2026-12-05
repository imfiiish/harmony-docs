---
title: "Location Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-locationkit-5111
fileName: js-apidiff-locationkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Location Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: geoLocationManager; API declaration: export interface Poi Difference: export interface Poi | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: id: string; Difference: id: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: confidence: number; Difference: confidence: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: name: string; Difference: name: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: latitude: number; Difference: latitude: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: longitude: number; Difference: longitude: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: administrativeArea: string; Difference: administrativeArea: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: subAdministrativeArea: string; Difference: subAdministrativeArea: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: locality: string; Difference: locality: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: subLocality: string; Difference: subLocality: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: Poi; API declaration: address: string; Difference: address: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: geoLocationManager; API declaration: export interface PoiInfo Difference: export interface PoiInfo | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: PoiInfo; API declaration: poiArray: Array<Poi>; Difference: poiArray: Array<Poi>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name: PoiInfo; API declaration: timestamp: number; Difference: timestamp: number; | api/@ohos.geoLocationManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ContinuousLocationRequest; API declaration: needPoi?: boolean; Difference: needPoi?: boolean; | api/@ohos.geoLocationManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SingleLocationRequest; API declaration: needPoi?: boolean; Difference: needPoi?: boolean; | api/@ohos.geoLocationManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Location; API declaration: poi?: PoiInfo; Difference: poi?: PoiInfo; | api/@ohos.geoLocationManager.d.ts |
