---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-6003
fileName: js-apidiff-connectivitykit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: wifiManager; API declaration: function on(type: 'hotspotStateChange', callback: Callback<number>): void; Difference: 202 | Class Name: wifiManager; API declaration: function on(type: 'hotspotStateChange', callback: Callback<number>): void; Difference: NA | api/@ohos.wifiManager.d.ts |
| Error code deleted | Class Name: wifiManager; API declaration: function off(type: 'hotspotStateChange', callback?: Callback<number>): void; Difference: 202 | Class Name: wifiManager; API declaration: function off(type: 'hotspotStateChange', callback?: Callback<number>): void; Difference: NA | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function disableWifi(): void; Difference: function disableWifi(): void; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name: access; API declaration: function enableBluetoothAsync(): Promise<void>; Difference: function enableBluetoothAsync(): Promise<void>; | api/@ohos.bluetooth.access.d.ts |
| API added | NA | Class Name: access; API declaration: function disableBluetoothAsync(): Promise<void>; Difference: function disableBluetoothAsync(): Promise<void>; | api/@ohos.bluetooth.access.d.ts |
| API added | NA | Class Name: ble; API declaration: enum GattDisconnectReason Difference: enum GattDisconnectReason | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattDisconnectReason; API declaration: CONN_TIMEOUT = 1 Difference: CONN_TIMEOUT = 1 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattDisconnectReason; API declaration: CONN_TERMINATE_PEER_USER = 2 Difference: CONN_TERMINATE_PEER_USER = 2 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattDisconnectReason; API declaration: CONN_TERMINATE_LOCAL_HOST = 3 Difference: CONN_TERMINATE_LOCAL_HOST = 3 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattDisconnectReason; API declaration: CONN_UNKNOWN = 4 Difference: CONN_UNKNOWN = 4 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: connection; API declaration: function getRemoteDeviceTransport(deviceId: string): BluetoothTransport; Difference: function getRemoteDeviceTransport(deviceId: string): BluetoothTransport; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: BluetoothTransport; API declaration: TRANSPORT_DUAL = 2 Difference: TRANSPORT_DUAL = 2 | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: BluetoothTransport; API declaration: TRANSPORT_UNKNOWN = 3 Difference: TRANSPORT_UNKNOWN = 3 | api/@ohos.bluetooth.connection.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BLEConnectionChangeState; API declaration: reason?: GattDisconnectReason; Difference: reason?: GattDisconnectReason; | api/@ohos.bluetooth.ble.d.ts |
