---
title: "Location Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-locationkit-7001
fileName: js-apidiff-locationkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Location Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：geoLocationManager； API declaration：function isGnssServiceSupported(): boolean; Difference：function isGnssServiceSupported(): boolean; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function isGnssFenceServiceSupported(): boolean; Difference：function isGnssFenceServiceSupported(): boolean; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function isCachedGnssServiceSupported(): boolean; Difference：function isCachedGnssServiceSupported(): boolean; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：function findMatchingWlan(wlanBssidArray: Array<string>, rssiThreshold: number, needStartScan: boolean): Promise<Array<MatchingWlanInfo>>; Difference：function findMatchingWlan(wlanBssidArray: Array<string>, rssiThreshold: number, needStartScan: boolean): Promise<Array<MatchingWlanInfo>>; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：Poi； API declaration：additionalInfo?: string; Difference：additionalInfo?: string; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：geoLocationManager； API declaration：export interface MatchingWlanInfo Difference：export interface MatchingWlanInfo | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：MatchingWlanInfo； API declaration：index: number; Difference：index: number; | api/@ohos.geoLocationManager.d.ts |
| API added | NA | Class Name：MatchingWlanInfo； API declaration：ssid: string; Difference：ssid: string; | api/@ohos.geoLocationManager.d.ts |
