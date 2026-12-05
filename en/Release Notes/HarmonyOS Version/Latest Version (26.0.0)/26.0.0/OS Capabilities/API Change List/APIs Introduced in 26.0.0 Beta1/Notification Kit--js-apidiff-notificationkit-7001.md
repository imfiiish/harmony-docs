---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-notificationkit-7001
fileName: js-apidiff-notificationkit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:06"
---
# Notification Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：export interface UserGrantSetting Difference：export interface UserGrantSetting | api/notification/NotificationCommonDef.d.ts |
| API added | NA | Class Name：UserGrantSetting； API declaration：readonly userGrantEnabled: boolean; Difference：readonly userGrantEnabled: boolean; | api/notification/NotificationCommonDef.d.ts |
| API added | NA | Class Name：UserGrantSetting； API declaration：readonly grantedBundleInfos?: Array<GrantedBundleInfo>; Difference：readonly grantedBundleInfos?: Array<GrantedBundleInfo>; | api/notification/NotificationCommonDef.d.ts |
| API added | NA | Class Name：notificationExtensionSubscription； API declaration：function openSubscriptionSettingsWithResult(context: UIAbilityContext): Promise<UserGrantSetting>; Difference：function openSubscriptionSettingsWithResult(context: UIAbilityContext): Promise<UserGrantSetting>; | api/@ohos.notificationExtensionSubscription.d.ts |
| API added | NA | Class Name：notificationExtensionSubscription； API declaration：export type UserGrantSetting = _UserGrantSetting; Difference：export type UserGrantSetting = _UserGrantSetting; | api/@ohos.notificationExtensionSubscription.d.ts |
| API added | NA | Class Name：notificationManager； API declaration：function openNotificationSettingsWithResult(context: UIAbilityContext): Promise<NotificationSetting>; Difference：function openNotificationSettingsWithResult(context: UIAbilityContext): Promise<NotificationSetting>; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name：NotificationSetting； API declaration：lockScreenEnabled?: boolean; Difference：lockScreenEnabled?: boolean; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name：NotificationSetting； API declaration：bannerEnabled?: boolean; Difference：bannerEnabled?: boolean; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name：NotificationSetting； API declaration：badgeNumberEnabled?: boolean; Difference：badgeNumberEnabled?: boolean; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name：NotificationSetting； API declaration：notificationEnabled?: boolean; Difference：notificationEnabled?: boolean; | api/@ohos.notificationManager.d.ts |
