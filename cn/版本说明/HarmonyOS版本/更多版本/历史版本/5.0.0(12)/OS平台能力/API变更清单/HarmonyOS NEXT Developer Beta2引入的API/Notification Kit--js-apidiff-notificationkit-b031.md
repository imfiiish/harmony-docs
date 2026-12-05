---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-notificationkit-b031
fileName: js-apidiff-notificationkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Notification Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：notificationManager； API声明：function requestEnableNotification(callback: AsyncCallback<void>): void; 差异内容：NA | 类名：notificationManager； API声明：function requestEnableNotification(callback: AsyncCallback<void>): void; 差异内容：12 | api/@ohos.notificationManager.d.ts |
| API废弃版本变更 | 类名：notificationManager； API声明：function requestEnableNotification(): Promise<void>; 差异内容：NA | 类名：notificationManager； API声明：function requestEnableNotification(): Promise<void>; 差异内容：12 | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：notificationManager； API声明：function isNotificationEnabledSync(): boolean; 差异内容：function isNotificationEnabledSync(): boolean; | api/@ohos.notificationManager.d.ts |
