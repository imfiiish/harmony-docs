---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6101
fileName: js-apidiff-mdmkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name: adminManager; API declaration: function disableAdmin(admin: Want, userId?: number): Promise<void>; Difference: ohos.permission.MANAGE_ENTERPRISE_DEVICE_ADMIN or ohos.permission.START_PROVISIONING_MESSAGE | Class Name: adminManager; API declaration: function disableAdmin(admin: Want, userId?: number): Promise<void>; Difference: ohos.permission.MANAGE_ENTERPRISE_DEVICE_ADMIN or ohos.permission.START_PROVISIONING_MESSAGE or ohos.permission.ENTERPRISE_DEACTIVATE_DEVICE_ADMIN | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare class EnterpriseAdminExtensionContext Difference: declare class EnterpriseAdminExtensionContext | api/application/EnterpriseAdminExtensionContext.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionContext; API declaration: startAbilityByAdmin(admin: Want, want: Want): Promise<void>; Difference: startAbilityByAdmin(admin: Want, want: Want): Promise<void>; | api/application/EnterpriseAdminExtensionContext.d.ts |
| API added | NA | Class Name: adminManager; API declaration: function enableDeviceAdmin(admin: Want): Promise<void>; Difference: function enableDeviceAdmin(admin: Want): Promise<void>; | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: adminManager; API declaration: function disableDeviceAdmin(admin: Want): Promise<void>; Difference: function disableDeviceAdmin(admin: Want): Promise<void>; | api/@ohos.enterprise.adminManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function getInstalledBundleList(admin: Want, accountId: number, bundleInfoGetFlag: number): Promise<Array<BundleInfo>>; Difference: function getInstalledBundleList(admin: Want, accountId: number, bundleInfoGetFlag: number): Promise<Array<BundleInfo>>; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: export enum BundleInfoGetFlag Difference: export enum BundleInfoGetFlag | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfoGetFlag; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfoGetFlag; API declaration: WITH_APPLICATION_INFO = 1 << 0 Difference: WITH_APPLICATION_INFO = 1 << 0 | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfoGetFlag; API declaration: WITH_SIGNATURE_INFO = 1 << 1 Difference: WITH_SIGNATURE_INFO = 1 << 1 | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: BundleInfoGetFlag; API declaration: WITH_APPLICATION_ICON_INFO = 1 << 2 Difference: WITH_APPLICATION_ICON_INFO = 1 << 2 | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: ApplicationInfo; API declaration: readonly iconData: string; Difference: readonly iconData: string; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function setAbilityDisabled(admin: Want, bundleName: string, accountId: number, abilityName: string, isDisabled: boolean): void; Difference: function setAbilityDisabled(admin: Want, bundleName: string, accountId: number, abilityName: string, isDisabled: boolean): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function isAbilityDisabled(admin: Want, bundleName: string, accountId: number, abilityName: string): boolean; Difference: function isAbilityDisabled(admin: Want, bundleName: string, accountId: number, abilityName: string): boolean; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: common; API declaration: export type EnterpriseAdminExtensionContext = _EnterpriseAdminExtensionContext.default; Difference: export type EnterpriseAdminExtensionContext = _EnterpriseAdminExtensionContext.default; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: context: EnterpriseAdminExtensionContext; Difference: context: EnterpriseAdminExtensionContext; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onDeviceAdminEnabled(bundleName: string): void; Difference: onDeviceAdminEnabled(bundleName: string): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onDeviceAdminDisabled(bundleName: string): void; Difference: onDeviceAdminDisabled(bundleName: string): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onLogCollected(result: common.Result): void; Difference: onLogCollected(result: common.Result): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onKeyEvent(keyEvent: systemManager.KeyEvent): void; Difference: onKeyEvent(keyEvent: systemManager.KeyEvent): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: networkManager; API declaration: enum LogType Difference: enum LogType | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: LogType; API declaration: NFLOG = 0 Difference: NFLOG = 0 | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: FirewallRule; API declaration: logType?: LogType; Difference: logType?: LogType; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: DomainFilterRule; API declaration: logType?: LogType; Difference: logType?: LogType; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: networkManager; API declaration: enum IpSetMode Difference: enum IpSetMode | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: IpSetMode; API declaration: STATIC = 0 Difference: STATIC = 0 | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: IpSetMode; API declaration: DHCP = 1 Difference: DHCP = 1 | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: networkManager; API declaration: interface InterfaceConfig Difference: interface InterfaceConfig | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: InterfaceConfig; API declaration: ipSetMode: IpSetMode; Difference: ipSetMode: IpSetMode; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: InterfaceConfig; API declaration: ipAddress?: string; Difference: ipAddress?: string; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: InterfaceConfig; API declaration: gateway?: string; Difference: gateway?: string; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: InterfaceConfig; API declaration: netMask?: string; Difference: netMask?: string; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: InterfaceConfig; API declaration: dnsServers?: string; Difference: dnsServers?: string; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: networkManager; API declaration: function setEthernetConfig(admin: Want, networkInterface: string, config: InterfaceConfig): void; Difference: function setEthernetConfig(admin: Want, networkInterface: string, config: InterfaceConfig): void; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: restrictions; API declaration: function setUserRestrictionForAccount(admin: Want, settingsItem: string, accountId: number, restricted: boolean): void; Difference: function setUserRestrictionForAccount(admin: Want, settingsItem: string, accountId: number, restricted: boolean): void; | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name: restrictions; API declaration: function getUserRestrictedForAccount(admin: Want \| null, settingsItem: string, accountId: number): boolean; Difference: function getUserRestrictedForAccount(admin: Want \| null, settingsItem: string, accountId: number): boolean; | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; Difference: function installEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, fd: number, accountId: number): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; Difference: function uninstallEnterpriseReSignatureCertificate(admin: Want, certificateAlias: string, accountId: number): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function addKeyEventPolicies(admin: Want, keyPolicies: Array<KeyEventPolicy>): void; Difference: function addKeyEventPolicies(admin: Want, keyPolicies: Array<KeyEventPolicy>): void; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function removeKeyEventPolicies(admin: Want, keyCodes: Array<KeyCode>): void; Difference: function removeKeyEventPolicies(admin: Want, keyCodes: Array<KeyCode>): void; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function getKeyEventPolicies(admin: Want): Array<KeyEventPolicy>; Difference: function getKeyEventPolicies(admin: Want): Array<KeyEventPolicy>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: interface KeyEventPolicy Difference: interface KeyEventPolicy | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEventPolicy; API declaration: keyCode: KeyCode; Difference: keyCode: KeyCode; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEventPolicy; API declaration: keyPolicy: KeyPolicy; Difference: keyPolicy: KeyPolicy; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: enum KeyCode Difference: enum KeyCode | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: POWER = 0 Difference: POWER = 0 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: VOLUME_UP = 1 Difference: VOLUME_UP = 1 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: VOLUME_DOWN = 2 Difference: VOLUME_DOWN = 2 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: BACK = 3 Difference: BACK = 3 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: HOME = 4 Difference: HOME = 4 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyCode; API declaration: RECENT = 5 Difference: RECENT = 5 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: enum KeyPolicy Difference: enum KeyPolicy | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyPolicy; API declaration: INTERCEPTION = 0 Difference: INTERCEPTION = 0 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyPolicy; API declaration: CUSTOM = 1 Difference: CUSTOM = 1 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: interface KeyEvent Difference: interface KeyEvent | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEvent; API declaration: keyCode: KeyCode; Difference: keyCode: KeyCode; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEvent; API declaration: keyAction: KeyAction; Difference: keyAction: KeyAction; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEvent; API declaration: actionTime: number; Difference: actionTime: number; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyEvent; API declaration: keyItems: Array<KeyItem>; Difference: keyItems: Array<KeyItem>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: enum KeyAction Difference: enum KeyAction | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyAction; API declaration: UNKNOWN = -1 Difference: UNKNOWN = -1 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyAction; API declaration: DOWN = 0 Difference: DOWN = 0 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyAction; API declaration: UP = 1 Difference: UP = 1 | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: interface KeyItem Difference: interface KeyItem | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyItem; API declaration: keyCode: KeyCode; Difference: keyCode: KeyCode; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyItem; API declaration: pressed: boolean; Difference: pressed: boolean; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: KeyItem; API declaration: downTime: number; Difference: downTime: number; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function startCollectLog(admin: Want): Promise<void>; Difference: function startCollectLog(admin: Want): Promise<void>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function finishLogCollected(admin: Want): void; Difference: function finishLogCollected(admin: Want): void; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: telephonyManager; API declaration: function hangupCalling(admin: Want): void; Difference: function hangupCalling(admin: Want): void; | api/@ohos.enterprise.telephonyManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\EnterpriseAdminExtensionContext.d.ts Difference: MDMKit | api/application/EnterpriseAdminExtensionContext.d.ts |
