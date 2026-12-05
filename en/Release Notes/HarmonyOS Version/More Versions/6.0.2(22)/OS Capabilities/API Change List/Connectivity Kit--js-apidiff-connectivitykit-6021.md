---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-6021
fileName: js-apidiff-connectivitykit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: GattClientDevice; API declaration: getRssiValue(callback: AsyncCallback<number>): void; Difference: 2900011 | Class Name: GattClientDevice; API declaration: getRssiValue(callback: AsyncCallback<number>): void; Difference: NA | api/@ohos.bluetooth.ble.d.ts |
| Error code deleted | Class Name: GattClientDevice; API declaration: getRssiValue(): Promise<number>; Difference: 2900011 | Class Name: GattClientDevice; API declaration: getRssiValue(): Promise<number>; Difference: NA | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: getService(serviceUuid: string): GattService; Difference: getService(serviceUuid: string): GattService; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: getServices(): GattService[]; Difference: getServices(): GattService[]; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: getConnectedState(deviceId: string): ProfileConnectionState; Difference: getConnectedState(deviceId: string): ProfileConnectionState; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: getConnectedState(): ProfileConnectionState; Difference: getConnectedState(): ProfileConnectionState; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: updateConnectionParam(param: ConnectionParam): Promise<void>; Difference: updateConnectionParam(param: ConnectionParam): Promise<void>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: on(type: 'serviceChange', callback: Callback<void>): void; Difference: on(type: 'serviceChange', callback: Callback<void>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: off(type: 'serviceChange', callback?: Callback<void>): void; Difference: off(type: 'serviceChange', callback?: Callback<void>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: advertiseFlags?: number; Difference: advertiseFlags?: number; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: manufacturerDataMap?: Map<number, Uint8Array>; Difference: manufacturerDataMap?: Map<number, Uint8Array>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: serviceDataMap?: Map<string, Uint8Array>; Difference: serviceDataMap?: Map<string, Uint8Array>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: serviceUuids?: string[]; Difference: serviceUuids?: string[]; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: txPowerLevel?: number; Difference: txPowerLevel?: number; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: advertisingDataMap?: Map<number, Uint8Array>; Difference: advertisingDataMap?: Map<number, Uint8Array>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ble; API declaration: enum ConnectionParam Difference: enum ConnectionParam | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ConnectionParam; API declaration: LOW_POWER = 1 Difference: LOW_POWER = 1 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ConnectionParam; API declaration: BALANCED = 2 Difference: BALANCED = 2 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ConnectionParam; API declaration: HIGH = 3 Difference: HIGH = 3 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: access; API declaration: function convertUuid(uuid: string): string; Difference: function convertUuid(uuid: string): string; | api/@ohos.bluetooth.access.d.ts |
| API added | NA | Class Name: socket; API declaration: function getMaxReceiveDataSize(clientSocket: number): number; Difference: function getMaxReceiveDataSize(clientSocket: number): number; | api/@ohos.bluetooth.socket.d.ts |
| API added | NA | Class Name: socket; API declaration: function getMaxTransmitDataSize(clientSocket: number): number; Difference: function getMaxTransmitDataSize(clientSocket: number): number; | api/@ohos.bluetooth.socket.d.ts |
| API added | NA | Class Name: socket; API declaration: function isConnected(clientSocket: number): boolean; Difference: function isConnected(clientSocket: number): boolean; | api/@ohos.bluetooth.socket.d.ts |
