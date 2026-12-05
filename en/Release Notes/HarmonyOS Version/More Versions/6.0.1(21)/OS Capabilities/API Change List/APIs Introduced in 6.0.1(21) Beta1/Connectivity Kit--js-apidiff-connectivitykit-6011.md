---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-6011
fileName: js-apidiff-connectivitykit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:11"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace common Difference: declare namespace common | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: common; API declaration: export interface BluetoothAddress Difference: export interface BluetoothAddress | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothAddress; API declaration: address: string; Difference: address: string; | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothAddress; API declaration: addressType: BluetoothAddressType; Difference: addressType: BluetoothAddressType; | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: common; API declaration: export enum BluetoothAddressType Difference: export enum BluetoothAddressType | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothAddressType; API declaration: VIRTUAL = 1 Difference: VIRTUAL = 1 | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothAddressType; API declaration: REAL = 2 Difference: REAL = 2 | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: ble; API declaration: function getConnectedBLEDevices(profile: BleProfile): Array<string>; Difference: function getConnectedBLEDevices(profile: BleProfile): Array<string>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ble; API declaration: enum BleProfile Difference: enum BleProfile | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BleProfile; API declaration: GATT = 1 Difference: GATT = 1 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BleProfile; API declaration: GATT_CLIENT = 2 Difference: GATT_CLIENT = 2 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BleProfile; API declaration: GATT_SERVER = 3 Difference: GATT_SERVER = 3 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: connection; API declaration: function pairDevice(deviceId: BluetoothAddress): Promise<void>; Difference: function pairDevice(deviceId: BluetoothAddress): Promise<void>; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: type BluetoothAddress = common.BluetoothAddress; Difference: type BluetoothAddress = common.BluetoothAddress; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function startScan(): void; Difference: function startScan(): void; | api/@ohos.wifiManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.bluetooth.common.d.ts Difference: ConnectivityKit | api/@ohos.bluetooth.common.d.ts |
