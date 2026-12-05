---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-notificationkit-6101
fileName: js-apidiff-notificationkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:13"
---
# Notification Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: notificationManager; API declaration: function isGeofenceEnabled(): Promise<boolean>; Difference: function isGeofenceEnabled(): Promise<boolean>; | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: notificationManager; API declaration: export enum PriorityNotificationType Difference: export enum PriorityNotificationType | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: PriorityNotificationType; API declaration: OTHER = 'OTHER' Difference: OTHER = 'OTHER' | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: PriorityNotificationType; API declaration: PRIMARY_CONTACT = 'PRIMARY_CONTACT' Difference: PRIMARY_CONTACT = 'PRIMARY_CONTACT' | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: PriorityNotificationType; API declaration: AT_ME = 'AT_ME' Difference: AT_ME = 'AT_ME' | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: PriorityNotificationType; API declaration: URGENT_MESSAGE = 'URGENT_MESSAGE' Difference: URGENT_MESSAGE = 'URGENT_MESSAGE' | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: PriorityNotificationType; API declaration: SCHEDULE_REMINDER = 'SCHEDULE_REMINDER' Difference: SCHEDULE_REMINDER = 'SCHEDULE_REMINDER' | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: NotificationFlags; API declaration: bannerEnabled?: NotificationFlagStatus; Difference: bannerEnabled?: NotificationFlagStatus; | api/notification/notificationFlags.d.ts |
| API added | NA | Class Name: NotificationFlags; API declaration: lockScreenEnabled?: NotificationFlagStatus; Difference: lockScreenEnabled?: NotificationFlagStatus; | api/notification/notificationFlags.d.ts |
| API added | NA | Class Name: NotificationRequest; API declaration: priorityNotificationType?: notificationManager.PriorityNotificationType; Difference: priorityNotificationType?: notificationManager.PriorityNotificationType; | api/notification/notificationRequest.d.ts |
| API added | NA | Class Name: NotificationRequest; API declaration: overlayIcon?: image.PixelMap; Difference: overlayIcon?: image.PixelMap; | api/notification/notificationRequest.d.ts |
