---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6021
fileName: js-apidiff-mdmkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace common Difference: declare namespace common | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: common; API declaration: export interface ApplicationInstance Difference: export interface ApplicationInstance | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ApplicationInstance; API declaration: appIdentifier: string; Difference: appIdentifier: string; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ApplicationInstance; API declaration: accountId: number; Difference: accountId: number; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ApplicationInstance; API declaration: appIndex: number; Difference: appIndex: number; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: common; API declaration: export enum ManagedPolicy Difference: export enum ManagedPolicy | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ManagedPolicy; API declaration: DEFAULT = 0 Difference: DEFAULT = 0 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ManagedPolicy; API declaration: DISALLOW = 1 Difference: DISALLOW = 1 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: ManagedPolicy; API declaration: FORCE_OPEN = 2 Difference: FORCE_OPEN = 2 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: common; API declaration: export interface InstallationResult Difference: export interface InstallationResult | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: InstallationResult; API declaration: result: Result; Difference: result: Result; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: InstallationResult; API declaration: message: string; Difference: message: string; | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: common; API declaration: export enum Result Difference: export enum Result | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: Result; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: Result; API declaration: FAIL = -1 Difference: FAIL = -1 | api/@ohos.enterprise.common.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function addUserNonStopApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; Difference: function addUserNonStopApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function removeUserNonStopApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; Difference: function removeUserNonStopApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function getUserNonStopApps(admin: Want): Array<common.ApplicationInstance>; Difference: function getUserNonStopApps(admin: Want): Array<common.ApplicationInstance>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function addFreezeExemptedApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; Difference: function addFreezeExemptedApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function removeFreezeExemptedApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; Difference: function removeFreezeExemptedApps(admin: Want, applicationInstances: Array<common.ApplicationInstance>): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function getFreezeExemptedApps(admin: Want): Array<common.ApplicationInstance>; Difference: function getFreezeExemptedApps(admin: Want): Array<common.ApplicationInstance>; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function installMarketApps(admin: Want, bundleNames: Array<string>): void; Difference: function installMarketApps(admin: Want, bundleNames: Array<string>): void; | api/@ohos.enterprise.bundleManager.d.ts |
| API added | NA | Class Name: EnterpriseAdminExtensionAbility; API declaration: onMarketAppInstallResult(bundleName: string, result: common.InstallationResult): void; Difference: onMarketAppInstallResult(bundleName: string, result: common.InstallationResult): void; | api/@ohos.enterprise.EnterpriseAdminExtensionAbility.d.ts |
| API added | NA | Class Name: FirewallRule; API declaration: family?: number; Difference: family?: number; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: DomainFilterRule; API declaration: family?: number; Difference: family?: number; | api/@ohos.enterprise.networkManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function setExternalSourceExtensionsPolicy(admin: Want, policy: common.ManagedPolicy): void; Difference: function setExternalSourceExtensionsPolicy(admin: Want, policy: common.ManagedPolicy): void; | api/@ohos.enterprise.securityManager.d.ts |
| API added | NA | Class Name: securityManager; API declaration: function getExternalSourceExtensionsPolicy(admin: Want): common.ManagedPolicy; Difference: function getExternalSourceExtensionsPolicy(admin: Want): common.ManagedPolicy; | api/@ohos.enterprise.securityManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.enterprise.common.d.ts Difference: MDMKit | api/@ohos.enterprise.common.d.ts |
