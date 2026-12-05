---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-7001
fileName: js-apidiff-connectivitykit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：connection； API declaration：function disconnectAllowedProfiles(deviceId: string): Promise<void>; Difference：function disconnectAllowedProfiles(deviceId: string): Promise<void>; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：function onAclStateChange(callback: Callback<AclStateResult>): void; Difference：function onAclStateChange(callback: Callback<AclStateResult>): void; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：function offAclStateChange(callback?: Callback<AclStateResult>): void; Difference：function offAclStateChange(callback?: Callback<AclStateResult>): void; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：interface AclStateResult Difference：interface AclStateResult | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：AclStateResult； API declaration：deviceId: string; Difference：deviceId: string; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：AclStateResult； API declaration：state: AclState; Difference：state: AclState; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：connection； API declaration：export enum AclState Difference：export enum AclState | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：AclState； API declaration：STATE_CONNECTED = 0 Difference：STATE_CONNECTED = 0 | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：AclState； API declaration：STATE_DISCONNECTED = 1 Difference：STATE_DISCONNECTED = 1 | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name：wifiManager； API declaration：function connectToCandidateConfig(settings: ConnectSettings): Promise<void>; Difference：function connectToCandidateConfig(settings: ConnectSettings): Promise<void>; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：wifiManager； API declaration：enum WifiCapability Difference：enum WifiCapability | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：WifiCapability； API declaration：WIFI_AUTO_ENABLE = 0 Difference：WIFI_AUTO_ENABLE = 0 | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：wifiManager； API declaration：interface ConnectSettings Difference：interface ConnectSettings | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：ConnectSettings； API declaration：networkId: number; Difference：networkId: number; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：ConnectSettings； API declaration：withUserAction?: boolean; Difference：withUserAction?: boolean; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：ConnectSettings； API declaration：userActionTimeout?: number; Difference：userActionTimeout?: number; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：ConnectSettings； API declaration：addNetworkToSystem?: boolean; Difference：addNetworkToSystem?: boolean; | api/@ohos.wifiManager.d.ts |
| API added | NA | Class Name：access； API declaration：function isBluetoothSupported(): boolean; Difference：function isBluetoothSupported(): boolean; | api/@ohos.bluetooth.access.d.ts |
| API added | NA | Class Name：GattServer； API declaration：removeAllServices(): void; Difference：removeAllServices(): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name：AdvertiseSetting； API declaration：isExtended?: boolean; Difference：isExtended?: boolean; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name：ScanOptions； API declaration：isExtended?: boolean; Difference：isExtended?: boolean; | api/@ohos.bluetooth.ble.d.ts |
