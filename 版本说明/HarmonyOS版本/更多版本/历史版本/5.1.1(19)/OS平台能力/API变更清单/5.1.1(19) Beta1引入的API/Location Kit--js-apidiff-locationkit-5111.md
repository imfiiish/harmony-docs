---
title: "Location Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-locationkit-5111
fileName: js-apidiff-locationkit-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:39"
---
# Location Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：geoLocationManager； API声明：export interface Poi 差异内容：export interface Poi | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：id: string; 差异内容：id: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：confidence: number; 差异内容：confidence: number; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：name: string; 差异内容：name: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：latitude: number; 差异内容：latitude: number; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：longitude: number; 差异内容：longitude: number; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：administrativeArea: string; 差异内容：administrativeArea: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：subAdministrativeArea: string; 差异内容：subAdministrativeArea: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：locality: string; 差异内容：locality: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：subLocality: string; 差异内容：subLocality: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：Poi； API声明：address: string; 差异内容：address: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：geoLocationManager； API声明：export interface PoiInfo 差异内容：export interface PoiInfo | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：PoiInfo； API声明：poiArray: Array<Poi>; 差异内容：poiArray: Array<Poi>; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：PoiInfo； API声明：timestamp: number; 差异内容：timestamp: number; | api/@ohos.geoLocationManager.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：ContinuousLocationRequest； API声明：needPoi?: boolean; 差异内容：needPoi?: boolean; | api/@ohos.geoLocationManager.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：SingleLocationRequest； API声明：needPoi?: boolean; 差异内容：needPoi?: boolean; | api/@ohos.geoLocationManager.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：Location； API声明：poi?: PoiInfo; 差异内容：poi?: PoiInfo; | api/@ohos.geoLocationManager.d.ts |
