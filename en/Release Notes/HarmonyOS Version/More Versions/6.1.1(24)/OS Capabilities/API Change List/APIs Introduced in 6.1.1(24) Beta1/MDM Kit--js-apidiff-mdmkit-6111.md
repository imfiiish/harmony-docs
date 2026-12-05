---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6111
fileName: js-apidiff-mdmkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: ManagedEvent; API declaration: MANAGED_EVENT_STARTUP_GUIDE_COMPLETED = 8 Difference: MANAGED_EVENT_STARTUP_GUIDE_COMPLETED = 8 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: ManagedEvent; API declaration: MANAGED_EVENT_BOOT_COMPLETED = 9 Difference: MANAGED_EVENT_BOOT_COMPLETED = 9 | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: KioskFeature; API declaration: ALLOW_GESTURE_CONTROL = 3 Difference: ALLOW_GESTURE_CONTROL = 3 | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: KioskFeature; API declaration: ALLOW_SIDE_DOCK = 4 Difference: ALLOW_SIDE_DOCK = 4 | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: interface DockInfo Difference: interface DockInfo | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: DockInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: DockInfo; API declaration: abilityName: string; Difference: abilityName: string; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: DockInfo; API declaration: index: number; Difference: index: number; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function addDockApp(admin: Want, bundleName: string, abilityName: string, index?: number): void; Difference: function addDockApp(admin: Want, bundleName: string, abilityName: string, index?: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function removeDockApp(admin: Want, bundleName: string, abilityName: string): void; Difference: function removeDockApp(admin: Want, bundleName: string, abilityName: string): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function getDockApps(admin: Want): Array<DockInfo>; Difference: function getDockApps(admin: Want): Array<DockInfo>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: common; API declaration: export enum StartupScene Difference: export enum StartupScene | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: StartupScene; API declaration: USER_SETUP = 0 Difference: USER_SETUP = 0 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: StartupScene; API declaration: OTA = 1 Difference: OTA = 1 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: StartupScene; API declaration: DEVICE_PROVISION = 2 Difference: DEVICE_PROVISION = 2 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: enum SettingsItem Difference: enum SettingsItem | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: SettingsItem; API declaration: FLOATING_NAVIGATION = 1 Difference: FLOATING_NAVIGATION = 1 | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: function setValueForAccount(admin: Want, item: SettingsItem, accountId: number, value: string): void; Difference: function setValueForAccount(admin: Want, item: SettingsItem, accountId: number, value: string): void; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: deviceSettings; API declaration: function getValueForAccount(admin: Want, item: SettingsItem, accountId: number): string; Difference: function getValueForAccount(admin: Want, item: SettingsItem, accountId: number): string; | api/@ohos.enterprise.deviceSettings.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onStartupGuideCompleted(scene: common.StartupScene): void; Difference: onStartupGuideCompleted(scene: common.StartupScene): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onDeviceBootCompleted(): void; Difference: onDeviceBootCompleted(): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; Difference: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; Difference: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; | api/@ohos.enterprise.securityManager.d.ts |
