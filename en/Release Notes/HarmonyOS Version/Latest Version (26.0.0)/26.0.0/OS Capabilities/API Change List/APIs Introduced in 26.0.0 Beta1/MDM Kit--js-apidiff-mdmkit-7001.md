---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-7001
fileName: js-apidiff-mdmkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name：usbManager； API declaration：function setUsbStorageDeviceAccessPolicy(admin: Want, usbPolicy: UsbPolicy): void; Difference：ohos.permission.ENTERPRISE_MANAGE_USB | Class Name：usbManager； API declaration：function setUsbStorageDeviceAccessPolicy(admin: Want, usbPolicy: UsbPolicy): void; Difference：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | api/@ohos.enterprise.usbManager.d.ts |
| Permission changed | Class Name：usbManager； API declaration：function getUsbStorageDeviceAccessPolicy(admin: Want): UsbPolicy; Difference：ohos.permission.ENTERPRISE_MANAGE_USB | Class Name：usbManager； API declaration：function getUsbStorageDeviceAccessPolicy(admin: Want): UsbPolicy; Difference：ohos.permission.ENTERPRISE_MANAGE_USB or ohos.permission.PERSONAL_MANAGE_RESTRICTIONS | api/@ohos.enterprise.usbManager.d.ts |
| API added | NA | Class Name：bluetoothManager； API declaration：function addDisallowedBluetoothProtocols(admin: Want, accountId: number, protocols: Array<Protocol>, policy: TransferPolicy): void; Difference：function addDisallowedBluetoothProtocols(admin: Want, accountId: number, protocols: Array<Protocol>, policy: TransferPolicy): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：bluetoothManager； API declaration：function removeDisallowedBluetoothProtocols(admin: Want, accountId: number, protocols: Array<Protocol>, policy: TransferPolicy): void; Difference：function removeDisallowedBluetoothProtocols(admin: Want, accountId: number, protocols: Array<Protocol>, policy: TransferPolicy): void; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：bluetoothManager； API declaration：function getDisallowedBluetoothProtocols(admin: Want \| null, accountId: number, policy: TransferPolicy): Array<Protocol>; Difference：function getDisallowedBluetoothProtocols(admin: Want \| null, accountId: number, policy: TransferPolicy): Array<Protocol>; | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：bluetoothManager； API declaration：export enum TransferPolicy Difference：export enum TransferPolicy | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：TransferPolicy； API declaration：SEND_ONLY = 0 Difference：SEND_ONLY = 0 | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：TransferPolicy； API declaration：RECEIVE_ONLY = 1 Difference：RECEIVE_ONLY = 1 | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：TransferPolicy； API declaration：RECEIVE_SEND = 2 Difference：RECEIVE_SEND = 2 | api/@ohos.enterprise.bluetoothManager.d.ts |
| API added | NA | Class Name：restrictions； API declaration：function setDisallowedPolicyForAccount(admin: Want, feature: FeatureForAccount, disallow: boolean, accountId: number): void; Difference：function setDisallowedPolicyForAccount(admin: Want, feature: FeatureForAccount, disallow: boolean, accountId: number): void; | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：restrictions； API declaration：function getDisallowedPolicyForAccount(admin: Want \| null, feature: FeatureForAccount, accountId: number): boolean; Difference：function getDisallowedPolicyForAccount(admin: Want \| null, feature: FeatureForAccount, accountId: number): boolean; | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：FeatureForDevice； API declaration：LOCAL_INPUT = 2 Difference：LOCAL_INPUT = 2 | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：FeatureForDevice； API declaration：CORE_DUMP = 6 Difference：CORE_DUMP = 6 | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：FeatureForDevice； API declaration：DISK_ERASURE = 8 Difference：DISK_ERASURE = 8 | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：restrictions； API declaration：enum FeatureForAccount Difference：enum FeatureForAccount | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：FeatureForAccount； API declaration：MULTI_WINDOW = 0 Difference：MULTI_WINDOW = 0 | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：FeatureForAccount； API declaration：SUPER_HUB = 2 Difference：SUPER_HUB = 2 | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name：ManagedEvent； API declaration：MANAGED_EVENT_BUNDLE_UPDATED = 10 Difference：MANAGED_EVENT_BUNDLE_UPDATED = 10 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name：ManagedEvent； API declaration：MANAGED_EVENT_POLICIES_CHANGED = 11 Difference：MANAGED_EVENT_POLICIES_CHANGED = 11 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：interface BundleStatsInfo Difference：interface BundleStatsInfo | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：BundleStatsInfo； API declaration：bundleName: string; Difference：bundleName: string; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：BundleStatsInfo； API declaration：appIndex: number; Difference：appIndex: number; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：BundleStatsInfo； API declaration：abilityInFgTotalTime: number; Difference：abilityInFgTotalTime: number; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function addAllowedNotificationBundles(admin: Want, bundleNames: Array<string>, accountId: number): void; Difference：function addAllowedNotificationBundles(admin: Want, bundleNames: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function removeAllowedNotificationBundles(admin: Want, bundleNames: Array<string>, accountId: number): void; Difference：function removeAllowedNotificationBundles(admin: Want, bundleNames: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function getAllowedNotificationBundles(admin: Want \| null, accountId: number): Array<string>; Difference：function getAllowedNotificationBundles(admin: Want \| null, accountId: number): Array<string>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function queryTrafficStats(admin: Want, bundleName: string, appIndex: number, accountId: number, networkInfo: statistics.NetworkInfo): Promise<statistics.NetStatsInfo>; Difference：function queryTrafficStats(admin: Want, bundleName: string, appIndex: number, accountId: number, networkInfo: statistics.NetworkInfo): Promise<statistics.NetStatsInfo>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function queryBundleStatsInfos(admin: Want, startTime: number, endTime: number, accountId: number): Array<BundleStatsInfo>; Difference：function queryBundleStatsInfos(admin: Want, startTime: number, endTime: number, accountId: number): Array<BundleStatsInfo>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function addHideLauncherIcon(admin: Want, bundleNames: Array<string>): void; Difference：function addHideLauncherIcon(admin: Want, bundleNames: Array<string>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function removeHideLauncherIcon(admin: Want, bundleNames: Array<string>): void; Difference：function removeHideLauncherIcon(admin: Want, bundleNames: Array<string>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：applicationManager； API declaration：function getHideLauncherIcon(admin: Want \| null): Array<string>; Difference：function getHideLauncherIcon(admin: Want \| null): Array<string>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name：bundleManager； API declaration：interface BundleStorageStats Difference：interface BundleStorageStats | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name：BundleStorageStats； API declaration：bundleName: string; Difference：bundleName: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name：BundleStorageStats； API declaration：appSize: number; Difference：appSize: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name：BundleStorageStats； API declaration：dataSize: number; Difference：dataSize: number; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name：bundleManager； API declaration：function getInstalledBundleStorageStats(admin: Want, bundleNames: Array<string>, accountId: number): Promise<Array<BundleStorageStats>>; Difference：function getInstalledBundleStorageStats(admin: Want, bundleNames: Array<string>, accountId: number): Promise<Array<BundleStorageStats>>; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name：common； API declaration：export interface PolicyChangedEvent Difference：export interface PolicyChangedEvent | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name：PolicyChangedEvent； API declaration：bundleName: string; Difference：bundleName: string; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name：PolicyChangedEvent； API declaration：functionName: string; Difference：functionName: string; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name：PolicyChangedEvent； API declaration：parameters: string; Difference：parameters: string; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name：PolicyChangedEvent； API declaration：time: number; Difference：time: number; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name：deviceSettings； API declaration：enum SwitchKey Difference：enum SwitchKey | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchKey； API declaration：NEARLINK = 0 Difference：NEARLINK = 0 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchKey； API declaration：BLUETOOTH = 1 Difference：BLUETOOTH = 1 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchKey； API declaration：WIFI = 2 Difference：WIFI = 2 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchKey； API declaration：NFC = 3 Difference：NFC = 3 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：deviceSettings； API declaration：enum SwitchStatus Difference：enum SwitchStatus | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchStatus； API declaration：ON = 0 Difference：ON = 0 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchStatus； API declaration：OFF = 1 Difference：OFF = 1 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：SwitchStatus； API declaration：FORCE_ON = 2 Difference：FORCE_ON = 2 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：deviceSettings； API declaration：function setSwitchStatus(admin: Want, key: SwitchKey, status: SwitchStatus): void; Difference：function setSwitchStatus(admin: Want, key: SwitchKey, status: SwitchStatus): void; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name：EnterpriseAdminExtensionAbility； API declaration：onBundleUpdated(bundleName: string, accountId: number): void; Difference：onBundleUpdated(bundleName: string, accountId: number): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name：EnterpriseAdminExtensionAbility； API declaration：onAdminPolicyChanged(event: common.PolicyChangedEvent): void; Difference：onAdminPolicyChanged(event: common.PolicyChangedEvent): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name：securityManager； API declaration：function setScreenLockDisabledForAccount(admin: Want, disable: boolean): void; Difference：function setScreenLockDisabledForAccount(admin: Want, disable: boolean): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name：securityManager； API declaration：function isScreenLockDisabledForAccount(admin: Want): boolean; Difference：function isScreenLockDisabledForAccount(admin: Want): boolean; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name：securityManager； API declaration：function setScreenWatermarkImage(admin: Want, pixelMap: image.PixelMap): void; Difference：function setScreenWatermarkImage(admin: Want, pixelMap: image.PixelMap): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name：securityManager； API declaration：function cancelScreenWatermarkImage(admin: Want): void; Difference：function cancelScreenWatermarkImage(admin: Want): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name：telephonyManager； API declaration：function activeSim(admin: Want, slotId: number): void; Difference：function activeSim(admin: Want, slotId: number): void; | api/@ohos.enterprise.telephonyManager.d.ts |
| API added | NA | Class Name：telephonyManager； API declaration：function deactiveSim(admin: Want, slotId: number): void; Difference：function deactiveSim(admin: Want, slotId: number): void; | api/@ohos.enterprise.telephonyManager.d.ts |
| API added | NA | Class Name：telephonyManager； API declaration：function setDefaultData(admin: Want, slotId: number): void; Difference：function setDefaultData(admin: Want, slotId: number): void; | api/@ohos.enterprise.telephonyManager.d.ts |
| API added | NA | Class Name：telephonyManager； API declaration：function getDefaultData(admin: Want): number; Difference：function getDefaultData(admin: Want): number; | api/@ohos.enterprise.telephonyManager.d.ts |
