---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-connectivitykit-b031
fileName: js-apidiff-connectivitykit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:37"
---
# Connectivity Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：connection； API声明：function setLocalName(name: string): void; 差异内容：NA | 类名：connection； API声明：function setLocalName(name: string): void; 差异内容：12 | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：connection； API声明：function getRemoteProfileUuids(deviceId: string, callback: AsyncCallback<Array<ProfileUuids>>): void; 差异内容：function getRemoteProfileUuids(deviceId: string, callback: AsyncCallback<Array<ProfileUuids>>): void; | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：connection； API声明：function getRemoteProfileUuids(deviceId: string): Promise<Array<ProfileUuids>>; 差异内容：function getRemoteProfileUuids(deviceId: string): Promise<Array<ProfileUuids>>; | api/@ohos.bluetooth.connection.d.ts |
| 新增API | NA | 类名：WifiDeviceConfig； API声明：wapiConfig?: WifiWapiConfig; 差异内容：wapiConfig?: WifiWapiConfig; | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：wifiManager； API声明： interface WifiWapiConfig 差异内容： interface WifiWapiConfig | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：WifiWapiConfig； API声明：wapiPskType: WapiPskType; 差异内容：wapiPskType: WapiPskType; | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：WifiWapiConfig； API声明：wapiAsCert: string; 差异内容：wapiAsCert: string; | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：WifiWapiConfig； API声明：wapiUserCert: string; 差异内容：wapiUserCert: string; | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：wifiManager； API声明： enum WapiPskType 差异内容： enum WapiPskType | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：WapiPskType； API声明：WAPI_PSK_ASCII = 0 差异内容：WAPI_PSK_ASCII = 0 | api/@ohos.wifiManager.d.ts |
| 新增API | NA | 类名：WapiPskType； API声明：WAPI_PSK_HEX = 1 差异内容：WAPI_PSK_HEX = 1 | api/@ohos.wifiManager.d.ts |
