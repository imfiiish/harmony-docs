---
title: "Location Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-locationkit-504
fileName: js-apidiff-locationkit-504
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.4(16) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:17"
---
# Location Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：geoLocationManager； API声明：function on(type: 'bluetoothScanResultChange', callback: Callback<BluetoothScanResult>): void; 差异内容：function on(type: 'bluetoothScanResultChange', callback: Callback<BluetoothScanResult>): void; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：geoLocationManager； API声明：function off(type: 'bluetoothScanResultChange', callback?: Callback<BluetoothScanResult>): void; 差异内容：function off(type: 'bluetoothScanResultChange', callback?: Callback<BluetoothScanResult>): void; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：geoLocationManager； API声明： export interface BluetoothScanResult 差异内容： export interface BluetoothScanResult | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：BluetoothScanResult； API声明：deviceId: string; 差异内容：deviceId: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：BluetoothScanResult； API声明：rssi: number; 差异内容：rssi: number; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：BluetoothScanResult； API声明：data?: ArrayBuffer; 差异内容：data?: ArrayBuffer; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：BluetoothScanResult； API声明：deviceName: string; 差异内容：deviceName: string; | api/@ohos.geoLocationManager.d.ts |
| 新增API | NA | 类名：BluetoothScanResult； API声明：connectable: boolean; 差异内容：connectable: boolean; | api/@ohos.geoLocationManager.d.ts |
