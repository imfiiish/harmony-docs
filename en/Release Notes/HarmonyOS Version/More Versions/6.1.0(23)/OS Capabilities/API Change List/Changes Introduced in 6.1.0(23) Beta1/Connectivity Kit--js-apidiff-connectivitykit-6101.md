---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-6101
fileName: js-apidiff-connectivitykit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: ble; API declaration: function startAdvertising(setting: AdvertiseSetting, advData: AdvertiseData, advResponse?: AdvertiseData): void; Difference: ohos.permission.ACCESS_BLUETOOTH | Class Name: ble; API declaration: function startAdvertising(setting: AdvertiseSetting, advData: AdvertiseData, advResponse?: AdvertiseData): void; Difference: ohos.permission.ACCESS_BLUETOOTH or (ohos.permission.ACCESS_BLUETOOTH and ohos.permission.MANAGE_BLUETOOTH_ADVERTISER_NAME) | api/@ohos.bluetooth.ble.d.ts |
| Permission changed | Class Name: ble; API declaration: function startAdvertising(advertisingParams: AdvertisingParams, callback: AsyncCallback<number>): void; Difference: ohos.permission.ACCESS_BLUETOOTH | Class Name: ble; API declaration: function startAdvertising(advertisingParams: AdvertisingParams, callback: AsyncCallback<number>): void; Difference: ohos.permission.ACCESS_BLUETOOTH or (ohos.permission.ACCESS_BLUETOOTH and ohos.permission.MANAGE_BLUETOOTH_ADVERTISER_NAME) | api/@ohos.bluetooth.ble.d.ts |
| Permission changed | Class Name: ble; API declaration: function startAdvertising(advertisingParams: AdvertisingParams): Promise<number>; Difference: ohos.permission.ACCESS_BLUETOOTH | Class Name: ble; API declaration: function startAdvertising(advertisingParams: AdvertisingParams): Promise<number>; Difference: ohos.permission.ACCESS_BLUETOOTH or (ohos.permission.ACCESS_BLUETOOTH and ohos.permission.MANAGE_BLUETOOTH_ADVERTISER_NAME) | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace partnerAgent Difference: declare namespace partnerAgent | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function isPartnerAgentSupported(): boolean; Difference: function isPartnerAgentSupported(): boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function bindDevice(deviceAddress: PartnerDeviceAddress, deviceCapability: DeviceCapability, businessCapability: BusinessCapability, partnerAgentExtensionAbilityName: string): Promise<void>; Difference: function bindDevice(deviceAddress: PartnerDeviceAddress, deviceCapability: DeviceCapability, businessCapability: BusinessCapability, partnerAgentExtensionAbilityName: string): Promise<void>; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function unbindDevice(deviceAddress: PartnerDeviceAddress): Promise<void>; Difference: function unbindDevice(deviceAddress: PartnerDeviceAddress): Promise<void>; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function isDeviceBound(deviceAddress: PartnerDeviceAddress): boolean; Difference: function isDeviceBound(deviceAddress: PartnerDeviceAddress): boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function getBoundDevices(): PartnerDeviceAddress[]; Difference: function getBoundDevices(): PartnerDeviceAddress[]; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: function isDeviceControlEnabled(deviceAddress: PartnerDeviceAddress): boolean; Difference: function isDeviceControlEnabled(deviceAddress: PartnerDeviceAddress): boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: interface DeviceCapability Difference: interface DeviceCapability | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: DeviceCapability; API declaration: supportBR?: boolean; Difference: supportBR?: boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: DeviceCapability; API declaration: supportBleAdvertiser?: boolean; Difference: supportBleAdvertiser?: boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: interface BusinessCapability Difference: interface BusinessCapability | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: BusinessCapability; API declaration: supportMediaControl?: boolean; Difference: supportMediaControl?: boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: BusinessCapability; API declaration: supportTelephonyControl?: boolean; Difference: supportTelephonyControl?: boolean; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: export interface PartnerDeviceAddress Difference: export interface PartnerDeviceAddress | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerDeviceAddress; API declaration: bluetoothAddress?: common.BluetoothAddress; Difference: bluetoothAddress?: common.BluetoothAddress; | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: partnerAgent; API declaration: export enum PartnerAgentExtensionAbilityDestroyReason Difference: export enum PartnerAgentExtensionAbilityDestroyReason | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbilityDestroyReason; API declaration: UNKNOWN_REASON = 0 Difference: UNKNOWN_REASON = 0 | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbilityDestroyReason; API declaration: USER_CLOSED_ABILITY = 1 Difference: USER_CLOSED_ABILITY = 1 | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbilityDestroyReason; API declaration: DEVICE_UNPAIRED = 2 Difference: DEVICE_UNPAIRED = 2 | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbilityDestroyReason; API declaration: DEVICE_LOST = 3 Difference: DEVICE_LOST = 3 | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbilityDestroyReason; API declaration: BLUETOOTH_DISABLED = 4 Difference: BLUETOOTH_DISABLED = 4 | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| API added | NA | Class Name: global; API declaration: type PartnerDeviceAddress = partnerAgent.PartnerDeviceAddress; Difference: type PartnerDeviceAddress = partnerAgent.PartnerDeviceAddress; | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: type PartnerAgentExtensionAbilityDestroyReason = partnerAgent.PartnerAgentExtensionAbilityDestroyReason; Difference: type PartnerAgentExtensionAbilityDestroyReason = partnerAgent.PartnerAgentExtensionAbilityDestroyReason; | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class PartnerAgentExtensionAbility Difference: export default class PartnerAgentExtensionAbility | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbility; API declaration: context: PartnerAgentExtensionContext; Difference: context: PartnerAgentExtensionContext; | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbility; API declaration: onDestroyWithReason(reason: PartnerAgentExtensionAbilityDestroyReason): void; Difference: onDestroyWithReason(reason: PartnerAgentExtensionAbilityDestroyReason): void; | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: PartnerAgentExtensionAbility; API declaration: onDeviceDiscovered(deviceAddress: PartnerDeviceAddress): void; Difference: onDeviceDiscovered(deviceAddress: PartnerDeviceAddress): void; | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class PartnerAgentExtensionContext Difference: export default class PartnerAgentExtensionContext | api/@ohos.FusionConnectivity.PartnerAgentExtensionContext.d.ts |
| API added | NA | Class Name: ble; API declaration: type BluetoothAddress = common.BluetoothAddress; Difference: type BluetoothAddress = common.BluetoothAddress; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: readPhy(deviceId: string): Promise<PhyValue>; Difference: readPhy(deviceId: string): Promise<PhyValue>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: setPhy(deviceId: string, phyValue: PhyValue): Promise<void>; Difference: setPhy(deviceId: string, phyValue: PhyValue): Promise<void>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: onBlePhyUpdate(callback: Callback<PhyValue>): void; Difference: onBlePhyUpdate(callback: Callback<PhyValue>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattServer; API declaration: offBlePhyUpdate(callback?: Callback<PhyValue>): void; Difference: offBlePhyUpdate(callback?: Callback<PhyValue>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: readPhy(): Promise<PhyValue>; Difference: readPhy(): Promise<PhyValue>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: setPhy(phyValue: PhyValue): Promise<void>; Difference: setPhy(phyValue: PhyValue): Promise<void>; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: onBlePhyUpdate(callback: Callback<PhyValue>): void; Difference: onBlePhyUpdate(callback: Callback<PhyValue>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: GattClientDevice; API declaration: offBlePhyUpdate(callback?: Callback<PhyValue>): void; Difference: offBlePhyUpdate(callback?: Callback<PhyValue>): void; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanResult; API declaration: address?: BluetoothAddress; Difference: address?: BluetoothAddress; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: AdvertiseData; API declaration: advertiseName?: string; Difference: advertiseName?: string; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanFilter; API declaration: address?: BluetoothAddress; Difference: address?: BluetoothAddress; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ScanFilter; API declaration: rssiThreshold?: number; Difference: rssiThreshold?: number; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ble; API declaration: enum BlePhy Difference: enum BlePhy | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BlePhy; API declaration: BLE_PHY_1M = 1 Difference: BLE_PHY_1M = 1 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BlePhy; API declaration: BLE_PHY_2M = 2 Difference: BLE_PHY_2M = 2 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BlePhy; API declaration: BLE_PHY_CODED = 3 Difference: BLE_PHY_CODED = 3 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ble; API declaration: enum CodedPhyMode Difference: enum CodedPhyMode | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: CodedPhyMode; API declaration: BLE_PHY_CODED_S2 = 1 Difference: BLE_PHY_CODED_S2 = 1 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: CodedPhyMode; API declaration: BLE_PHY_CODED_S8 = 2 Difference: BLE_PHY_CODED_S8 = 2 | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: ble; API declaration: interface PhyValue Difference: interface PhyValue | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: PhyValue; API declaration: txPhy: BlePhy; Difference: txPhy: BlePhy; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: PhyValue; API declaration: rxPhy: BlePhy; Difference: rxPhy: BlePhy; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: PhyValue; API declaration: phyMode?: CodedPhyMode; Difference: phyMode?: CodedPhyMode; | api/@ohos.bluetooth.ble.d.ts |
| API added | NA | Class Name: BluetoothAddress; API declaration: rawAddressType?: BluetoothRawAddressType; Difference: rawAddressType?: BluetoothRawAddressType; | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: common; API declaration: export enum BluetoothRawAddressType Difference: export enum BluetoothRawAddressType | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothRawAddressType; API declaration: PUBLIC = 0 Difference: PUBLIC = 0 | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: BluetoothRawAddressType; API declaration: RANDOM = 1 Difference: RANDOM = 1 | api/@ohos.bluetooth.common.d.ts |
| API added | NA | Class Name: connection; API declaration: function onScanModeChange(callback: Callback<ScanMode>): void; Difference: function onScanModeChange(callback: Callback<ScanMode>): void; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: connection; API declaration: function offScanModeChange(callback?: Callback<ScanMode>): void; Difference: function offScanModeChange(callback?: Callback<ScanMode>): void; | api/@ohos.bluetooth.connection.d.ts |
| API added | NA | Class Name: hid; API declaration: type BluetoothAddress = common.BluetoothAddress; Difference: type BluetoothAddress = common.BluetoothAddress; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: function createHidDeviceProfile(): HidDeviceProfile; Difference: function createHidDeviceProfile(): HidDeviceProfile; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface HidDeviceProfile Difference: interface HidDeviceProfile | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: registerHidDevice(sdp: HidDeviceSdp, inQos: HidDeviceQos, outQos: HidDeviceQos, callback: Callback<boolean>): void; Difference: registerHidDevice(sdp: HidDeviceSdp, inQos: HidDeviceQos, outQos: HidDeviceQos, callback: Callback<boolean>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: unregisterHidDevice(): void; Difference: unregisterHidDevice(): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: connect(deviceId: BluetoothAddress): void; Difference: connect(deviceId: BluetoothAddress): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: disconnect(): void; Difference: disconnect(): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: sendReport(id: number, reportData: Uint8Array): void; Difference: sendReport(id: number, reportData: Uint8Array): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: replyReport(type: ReportType, id: number, reportData: Uint8Array): void; Difference: replyReport(type: ReportType, id: number, reportData: Uint8Array): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: reportError(error: ErrorReason): void; Difference: reportError(error: ErrorReason): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: onGetReport(callback: Callback<GetReportData>): void; Difference: onGetReport(callback: Callback<GetReportData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: offGetReport(callback?: Callback<GetReportData>): void; Difference: offGetReport(callback?: Callback<GetReportData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: onSetReport(callback: Callback<SetReportData>): void; Difference: onSetReport(callback: Callback<SetReportData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: offSetReport(callback?: Callback<SetReportData>): void; Difference: offSetReport(callback?: Callback<SetReportData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: onInterruptDataReceived(callback: Callback<InterruptData>): void; Difference: onInterruptDataReceived(callback: Callback<InterruptData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: offInterruptDataReceived(callback?: Callback<InterruptData>): void; Difference: offInterruptDataReceived(callback?: Callback<InterruptData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: onSetProtocol(callback: Callback<ProtocolData>): void; Difference: onSetProtocol(callback: Callback<ProtocolData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: offSetProtocol(callback?: Callback<ProtocolData>): void; Difference: offSetProtocol(callback?: Callback<ProtocolData>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: onVirtualCableUnplug(callback: Callback<void>): void; Difference: onVirtualCableUnplug(callback: Callback<void>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceProfile; API declaration: offVirtualCableUnplug(callback?: Callback<void>): void; Difference: offVirtualCableUnplug(callback?: Callback<void>): void; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface HidDeviceSdp Difference: interface HidDeviceSdp | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceSdp; API declaration: name: string; Difference: name: string; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceSdp; API declaration: description: string; Difference: description: string; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceSdp; API declaration: provider: string; Difference: provider: string; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceSdp; API declaration: subclass: Subclass; Difference: subclass: Subclass; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceSdp; API declaration: descriptors: Uint8Array; Difference: descriptors: Uint8Array; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface HidDeviceQos Difference: interface HidDeviceQos | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: serviceType?: ServiceType; Difference: serviceType?: ServiceType; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: tokenRate?: number; Difference: tokenRate?: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: tokenBucketSize?: number; Difference: tokenBucketSize?: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: peakBandwidth?: number; Difference: peakBandwidth?: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: latency?: number; Difference: latency?: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: HidDeviceQos; API declaration: delayVariation?: number; Difference: delayVariation?: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface GetReportData Difference: interface GetReportData | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: GetReportData; API declaration: type: ReportType; Difference: type: ReportType; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: GetReportData; API declaration: id: number; Difference: id: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: GetReportData; API declaration: bufferSize: number; Difference: bufferSize: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface SetReportData Difference: interface SetReportData | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: SetReportData; API declaration: type: ReportType; Difference: type: ReportType; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: SetReportData; API declaration: id: number; Difference: id: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: SetReportData; API declaration: data: Uint8Array; Difference: data: Uint8Array; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface InterruptData Difference: interface InterruptData | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: InterruptData; API declaration: id: number; Difference: id: number; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: InterruptData; API declaration: data: Uint8Array; Difference: data: Uint8Array; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: interface ProtocolData Difference: interface ProtocolData | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ProtocolData; API declaration: protocol: ProtocolType; Difference: protocol: ProtocolType; | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: enum Subclass Difference: enum Subclass | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_UNCATEGORIZED = 0 Difference: SUBCLASS_UNCATEGORIZED = 0 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_JOYSTICK = 1 Difference: SUBCLASS_JOYSTICK = 1 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_GAMEPAD = 2 Difference: SUBCLASS_GAMEPAD = 2 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_REMOTE_CONTROL = 3 Difference: SUBCLASS_REMOTE_CONTROL = 3 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_SENSING_DEVICE = 4 Difference: SUBCLASS_SENSING_DEVICE = 4 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_DIGITIZER_TABLET = 5 Difference: SUBCLASS_DIGITIZER_TABLET = 5 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_CARD_READER = 6 Difference: SUBCLASS_CARD_READER = 6 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_KEYBOARD = 64 Difference: SUBCLASS_KEYBOARD = 64 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_MOUSE = 128 Difference: SUBCLASS_MOUSE = 128 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: Subclass; API declaration: SUBCLASS_COMBO = 192 Difference: SUBCLASS_COMBO = 192 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: enum ReportType Difference: enum ReportType | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ReportType; API declaration: REPORT_TYPE_INPUT = 1 Difference: REPORT_TYPE_INPUT = 1 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ReportType; API declaration: REPORT_TYPE_OUTPUT = 2 Difference: REPORT_TYPE_OUTPUT = 2 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ReportType; API declaration: REPORT_TYPE_FEATURE = 3 Difference: REPORT_TYPE_FEATURE = 3 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: enum ServiceType Difference: enum ServiceType | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ServiceType; API declaration: SERVICE_NO_TRAFFIC = 0 Difference: SERVICE_NO_TRAFFIC = 0 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ServiceType; API declaration: SERVICE_BEST_EFFORT = 1 Difference: SERVICE_BEST_EFFORT = 1 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ServiceType; API declaration: SERVICE_GUARANTEED = 2 Difference: SERVICE_GUARANTEED = 2 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: enum ErrorReason Difference: enum ErrorReason | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_SUCCESS = 0 Difference: RSP_SUCCESS = 0 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_NOT_READY = 1 Difference: RSP_NOT_READY = 1 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_INVALID_REPORT_ID = 2 Difference: RSP_INVALID_REPORT_ID = 2 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_UNSUPPORTED_REQ = 3 Difference: RSP_UNSUPPORTED_REQ = 3 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_INVALID_PARAM = 4 Difference: RSP_INVALID_PARAM = 4 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ErrorReason; API declaration: RSP_UNKNOWN = 14 Difference: RSP_UNKNOWN = 14 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: hid; API declaration: enum ProtocolType Difference: enum ProtocolType | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ProtocolType; API declaration: PROTOCOL_BOOT_MODE = 0 Difference: PROTOCOL_BOOT_MODE = 0 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: ProtocolType; API declaration: PROTOCOL_REPORT_MODE = 1 Difference: PROTOCOL_REPORT_MODE = 1 | api/@ohos.bluetooth.hid.d.ts |
| API added | NA | Class Name: WifiP2PConfig; API declaration: goFreq?: number; Difference: goFreq?: number; | api/@ohos.wifiManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.FusionConnectivity.partnerAgent.d.ts Difference: ConnectivityKit | api/@ohos.FusionConnectivity.partnerAgent.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts Difference: ConnectivityKit | api/@ohos.FusionConnectivity.PartnerAgentExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.FusionConnectivity.PartnerAgentExtensionContext.d.ts Difference: ConnectivityKit | api/@ohos.FusionConnectivity.PartnerAgentExtensionContext.d.ts |
