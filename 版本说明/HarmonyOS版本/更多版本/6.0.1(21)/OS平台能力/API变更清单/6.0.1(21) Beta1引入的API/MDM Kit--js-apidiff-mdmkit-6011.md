---
title: "MDM Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-mdmkit-6011
fileName: js-apidiff-mdmkit-6011
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.1(21) > OS平台能力 > API变更清单 > 6.0.1(21) Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# MDM Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：applicationManager； API声明：function addDisallowedRunningBundlesSync(admin: Want, appIds: Array<string>, accountId?: number): void; 差异内容：NA | 类名：applicationManager； API声明：function addDisallowedRunningBundlesSync(admin: Want, appIds: Array<string>, accountId?: number): void; 差异内容：9200010 | api/@ohos.enterprise.applicationManager.d.ts |
| 新增错误码 | 类名：restrictions； API声明：function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; 差异内容：NA | 类名：restrictions； API声明：function setDisallowedPolicy(admin: Want, feature: string, disallow: boolean): void; 差异内容：9200013 | api/@ohos.enterprise.restrictions.d.ts |
| 函数变更 | 类名：restrictions； API声明：function getDisallowedPolicy(admin: Want, feature: string): boolean; 差异内容：admin: Want | 类名：restrictions； API声明：function getDisallowedPolicy(admin: Want \| null, feature: string): boolean; 差异内容：admin: Want \| null | api/@ohos.enterprise.restrictions.d.ts |
| 新增API | NA | 类名：applicationManager； API声明：function addAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; 差异内容：function addAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| 新增API | NA | 类名：applicationManager； API声明：function removeAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; 差异内容：function removeAllowedRunningBundles(admin: Want, appIdentifiers: Array<string>, accountId: number): void; | api/@ohos.enterprise.applicationManager.d.ts |
| 新增API | NA | 类名：applicationManager； API声明：function getAllowedRunningBundles(admin: Want, accountId: number): Array<string>; 差异内容：function getAllowedRunningBundles(admin: Want, accountId: number): Array<string>; | api/@ohos.enterprise.applicationManager.d.ts |
