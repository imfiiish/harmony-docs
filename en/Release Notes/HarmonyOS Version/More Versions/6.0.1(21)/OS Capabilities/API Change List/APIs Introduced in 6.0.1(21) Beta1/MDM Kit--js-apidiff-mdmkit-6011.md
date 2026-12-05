---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mdmkit-6011
fileName: js-apidiff-mdmkit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# MDM Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: applicationManager; API declaration: function addDisallowedRunningBundlesSync(admin: Want, appIds: Array<string>, accountId?: number): void; Difference: NA | Class Name: applicationManager; API declaration: function addDisallowedRunningBundlesSync(admin: Want, appIds: Array<string>, accountId?: number): void; Difference: 9200010 | api/@ohos.enterprise.applicationManager.d.ts |
| Error code added | Class Name: restrictions; API declaration: function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; Difference: NA | Class Name: restrictions; API declaration: function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; Difference: 9200013 | api/@ohos.enterprise.restrictions.d.ts |
| Function changed | Class Name: restrictions; API declaration: function getDisallowedPolicy(admin: Want, feature: string): boolean; Difference: admin: Want | Class Name: restrictions; API declaration: function getDisallowedPolicy(admin: Want \| null, feature: string): boolean; Difference: admin: Want \| null | api/@ohos.enterprise.restrictions.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function addAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; Difference: function addAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function removeAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; Difference: function removeAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| API added | NA | Class Name: applicationManager; API declaration: function getAllowedRunningBundles(admin: Want, accountId: number): Array<string>; Difference: function getAllowedRunningBundles(admin: Want, accountId: number): Array<string>; | api/@ohos.enterprise.applicationManager.d.ts |
