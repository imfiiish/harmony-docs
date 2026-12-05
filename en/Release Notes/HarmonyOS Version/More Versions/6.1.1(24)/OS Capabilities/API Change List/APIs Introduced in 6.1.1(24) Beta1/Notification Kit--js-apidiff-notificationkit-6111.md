---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-notificationkit-6111
fileName: js-apidiff-notificationkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Notification Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export interface NotificationParameters Difference: export interface NotificationParameters | api/notification/notificationRequest.d.ts |
| API added | NA | Class Name: NotificationParameters; API declaration: wantAction?: string; Difference: wantAction?: string; | api/notification/notificationRequest.d.ts |
| API added | NA | Class Name: NotificationParameters; API declaration: wantUri?: string; Difference: wantUri?: string; | api/notification/notificationRequest.d.ts |
| API added | NA | Class Name: NotificationParameters; API declaration: wantParameters?: Record<string, Object>; Difference: wantParameters?: Record<string, Object>; | api/notification/notificationRequest.d.ts |
| API added | NA | Class Name: notificationManager; API declaration: function getNotificationParameters(id: number, label?: string): Promise<NotificationParameters>; Difference: function getNotificationParameters(id: number, label?: string): Promise<NotificationParameters>; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: notificationManager; API declaration: export type NotificationParameters = _NotificationParameters; Difference: export type NotificationParameters = _NotificationParameters; | api/@ohos.notificationManager.d.ts |
