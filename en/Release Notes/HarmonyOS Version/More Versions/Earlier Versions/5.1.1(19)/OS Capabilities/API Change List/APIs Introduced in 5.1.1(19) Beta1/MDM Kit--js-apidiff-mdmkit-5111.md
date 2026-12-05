---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-5111
fileName: js-apidiff-mdmkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: accountManager; API declaration: interface DomainAccountPolicy Difference: interface DomainAccountPolicy | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: DomainAccountPolicy; API declaration: authenticationValidityPeriod?: number; Difference: authenticationValidityPeriod?: number; | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: DomainAccountPolicy; API declaration: passwordValidityPeriod?: number; Difference: passwordValidityPeriod?: number; | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: DomainAccountPolicy; API declaration: passwordExpirationNotification?: number; Difference: passwordExpirationNotification?: number; | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: accountManager; API declaration: function setDomainAccountPolicy(admin: Want, domainAccountInfo: osAccount.DomainAccountInfo, policy: DomainAccountPolicy): void; Difference: function setDomainAccountPolicy(admin: Want, domainAccountInfo: osAccount.DomainAccountInfo, policy: DomainAccountPolicy): void; | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: accountManager; API declaration: function getDomainAccountPolicy(admin: Want, domainAccountInfo: osAccount.DomainAccountInfo): DomainAccountPolicy; Difference: function getDomainAccountPolicy(admin: Want, domainAccountInfo: osAccount.DomainAccountInfo): DomainAccountPolicy; | api/@ohos.enterprise.accountManager.d.ts |
| API added | NA | Class Name: systemManager; API declaration: function getUpdateAuthData(admin: Want): Promise<string>; Difference: function getUpdateAuthData(admin: Want): Promise<string>; | api/@ohos.enterprise.systemManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: interface WifiAccessInfo Difference: interface WifiAccessInfo | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: WifiAccessInfo; API declaration: ssid: string; Difference: ssid: string; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: WifiAccessInfo; API declaration: bssid?: string; Difference: bssid?: string; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function addDisallowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; Difference: function addDisallowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function removeDisallowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; Difference: function removeDisallowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function getDisallowedWifiList(admin: Want): Array<WifiAccessInfo>; Difference: function getDisallowedWifiList(admin: Want): Array<WifiAccessInfo>; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function addAllowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; Difference: function addAllowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function removeAllowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; Difference: function removeAllowedWifiList(admin: Want, list: Array<WifiAccessInfo>): void; | api/@ohos.enterprise.wifiManager.d.ts |
| API added | NA | Class Name: wifiManager; API declaration: function getAllowedWifiList(admin: Want): Array<WifiAccessInfo>; Difference: function getAllowedWifiList(admin: Want): Array<WifiAccessInfo>; | api/@ohos.enterprise.wifiManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InstallParam; API declaration: parameters?: Record<string, string>; Difference: parameters?: Record<string, string>; | api/@ohos.enterprise.bundleManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: UpdatePackageInfo; API declaration: authInfo?: string; Difference: authInfo?: string; | api/@ohos.enterprise.systemManager.d.ts |
