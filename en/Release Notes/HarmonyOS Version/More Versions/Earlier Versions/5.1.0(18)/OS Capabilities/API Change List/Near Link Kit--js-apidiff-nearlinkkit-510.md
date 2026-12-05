---
title: "Near Link Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-nearlinkkit-510
fileName: js-apidiff-nearlinkkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Near Link Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace dataTransfer Difference: declare namespace dataTransfer | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: type ConnectionState = constant.ConnectionState; Difference: type ConnectionState = constant.ConnectionState; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function createPort(uuid: string): void; Difference: function createPort(uuid: string): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function destroyPort(uuid: string): void; Difference: function destroyPort(uuid: string): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function connect(params: ConnectionParams): Promise<void>; Difference: function connect(params: ConnectionParams): Promise<void>; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function disconnect(params: ConnectionParams): Promise<void>; Difference: function disconnect(params: ConnectionParams): Promise<void>; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function on(type: 'connectionStateChanged', callback: Callback<ConnectionResult>): void; Difference: function on(type: 'connectionStateChanged', callback: Callback<ConnectionResult>): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function off(type: 'connectionStateChanged', callback?: Callback<ConnectionResult>): void; Difference: function off(type: 'connectionStateChanged', callback?: Callback<ConnectionResult>): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function getConnectionState(params: ConnectionStateParams): ConnectionState; Difference: function getConnectionState(params: ConnectionStateParams): ConnectionState; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function writeData(params: DataParams): Promise<void>; Difference: function writeData(params: DataParams): Promise<void>; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function on(type: 'readData', callback: Callback<DataParams>): void; Difference: function on(type: 'readData', callback: Callback<DataParams>): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: function off(type: 'readData', callback?: Callback<DataParams>): void; Difference: function off(type: 'readData', callback?: Callback<DataParams>): void; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: interface ConnectionParams Difference: interface ConnectionParams | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionParams; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionParams; API declaration: uuid: string; Difference: uuid: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionParams; API declaration: mtu?: number; Difference: mtu?: number; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionParams; API declaration: transferMode?: TransferMode; Difference: transferMode?: TransferMode; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: interface DataParams Difference: interface DataParams | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: DataParams; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: DataParams; API declaration: uuid: string; Difference: uuid: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: DataParams; API declaration: data: ArrayBuffer; Difference: data: ArrayBuffer; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: interface ConnectionResult Difference: interface ConnectionResult | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionResult; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionResult; API declaration: uuid: string; Difference: uuid: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionResult; API declaration: mtu: number; Difference: mtu: number; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionResult; API declaration: state: ConnectionState; Difference: state: ConnectionState; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: interface ConnectionStateParams Difference: interface ConnectionStateParams | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionStateParams; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: ConnectionStateParams; API declaration: uuid: string; Difference: uuid: string; | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: dataTransfer; API declaration: enum TransferMode Difference: enum TransferMode | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: TransferMode; API declaration: BASIC = 0 Difference: BASIC = 0 | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: TransferMode; API declaration: RELIABLE = 1 Difference: RELIABLE = 1 | api/@hms.nearlink.dataTransfer.d.ts |
| API added | NA | Class Name: DeviceClass; API declaration: DEVICE_VEHICLE_KEY = 0x001003 Difference: DEVICE_VEHICLE_KEY = 0x001003 | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: DeviceClass; API declaration: DEVICE_VEHICLE_LOCK = 0x001004 Difference: DEVICE_VEHICLE_LOCK = 0x001004 | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: constant; API declaration: export enum AcbState Difference: export enum AcbState | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: AcbState; API declaration: DISCONNECTED = 0 Difference: DISCONNECTED = 0 | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: AcbState; API declaration: CONNECTED = 1 Difference: CONNECTED = 1 | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: AcbState; API declaration: ENCRYPTED = 2 Difference: ENCRYPTED = 2 | api/@hms.nearlink.constant.d.ts |
| API added | NA | Class Name: manager; API declaration: type AcbState = constant.AcbState; Difference: type AcbState = constant.AcbState; | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: manager; API declaration: function on(type: 'acbStateChange', callback: Callback<AcbStateParam>): void; Difference: function on(type: 'acbStateChange', callback: Callback<AcbStateParam>): void; | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: manager; API declaration: function off(type: 'acbStateChange', callback?: Callback<AcbStateParam>): void; Difference: function off(type: 'acbStateChange', callback?: Callback<AcbStateParam>): void; | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingReason; API declaration: PAIRING_REASON_PROFILE_UNSUPPORTED = 2 Difference: PAIRING_REASON_PROFILE_UNSUPPORTED = 2 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingReason; API declaration: PAIRING_REASON_EXCEED_ACB_MAX = 3 Difference: PAIRING_REASON_EXCEED_ACB_MAX = 3 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingReason; API declaration: PAIRING_REASON_REMOTE_CANCELED = 4 Difference: PAIRING_REASON_REMOTE_CANCELED = 4 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingReason; API declaration: PAIRING_REASON_LOCAL_CANCELED = 5 Difference: PAIRING_REASON_LOCAL_CANCELED = 5 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingType; API declaration: PAIRING_TYPE_PASSCODE = 1 Difference: PAIRING_TYPE_PASSCODE = 1 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: PairingType; API declaration: PAIRING_TYPE_NUMBER_COMPARE = 2 Difference: PAIRING_TYPE_NUMBER_COMPARE = 2 | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: manager; API declaration: interface AcbStateParam Difference: interface AcbStateParam | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: AcbStateParam; API declaration: address: string; Difference: address: string; | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: AcbStateParam; API declaration: state: AcbState; Difference: state: AcbState; | api/@hms.nearlink.manager.d.ts |
| API added | NA | Class Name: remoteDevice; API declaration: type AcbState = constant.AcbState; Difference: type AcbState = constant.AcbState; | api/@hms.nearlink.remoteDevice.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.nearlink.dataTransfer.d.ts Difference: NearLinkKit | api/@hms.nearlink.dataTransfer.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: RemoteDevice; API declaration: startPairing(): Promise<void>; Difference: startPairing(): Promise<void>; | api/@hms.nearlink.remoteDevice.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: RemoteDevice; API declaration: getAcbState(): AcbState; Difference: getAcbState(): AcbState; | api/@hms.nearlink.remoteDevice.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ScanResults; API declaration: deviceClass?: constant.DeviceClass; Difference: deviceClass?: constant.DeviceClass; | api/@hms.nearlink.scan.d.ts |
