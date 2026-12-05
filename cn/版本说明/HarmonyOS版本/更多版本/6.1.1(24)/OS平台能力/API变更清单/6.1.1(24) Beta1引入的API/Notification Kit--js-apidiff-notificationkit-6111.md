---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-notificationkit-6111
fileName: js-apidiff-notificationkit-6111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.1(24) > OS平台能力 > API变更清单 > 6.1.1(24) Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Notification Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：export interface NotificationParameters 差异内容：export interface NotificationParameters | api/notification/notificationRequest.d.ts |
| 新增API | NA | 类名：NotificationParameters； API声明：wantAction?: string; 差异内容：wantAction?: string; | api/notification/notificationRequest.d.ts |
| 新增API | NA | 类名：NotificationParameters； API声明：wantUri?: string; 差异内容：wantUri?: string; | api/notification/notificationRequest.d.ts |
| 新增API | NA | 类名：NotificationParameters； API声明：wantParameters?: Record<string, Object>; 差异内容：wantParameters?: Record<string, Object>; | api/notification/notificationRequest.d.ts |
| 新增API | NA | 类名：notificationManager； API声明：function getNotificationParameters(id: number, label?: string): Promise<NotificationParameters>; 差异内容：function getNotificationParameters(id: number, label?: string): Promise<NotificationParameters>; | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：notificationManager； API声明：export type NotificationParameters = _NotificationParameters; 差异内容：export type NotificationParameters = _NotificationParameters; | api/@ohos.notificationManager.d.ts |
