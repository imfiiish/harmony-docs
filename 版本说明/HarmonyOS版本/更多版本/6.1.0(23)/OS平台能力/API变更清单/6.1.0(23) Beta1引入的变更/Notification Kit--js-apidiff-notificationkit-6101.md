---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-notificationkit-6101
fileName: js-apidiff-notificationkit-6101
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.1.0(23) > OS平台能力 > API变更清单 > 6.1.0(23) Beta1引入的变更"
updated: "2026-11-30 09:44:21"
---
# Notification Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：notificationManager； API声明：function isGeofenceEnabled(): Promise<boolean>; 差异内容：function isGeofenceEnabled(): Promise<boolean>; | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：notificationManager； API声明：export enum PriorityNotificationType 差异内容：export enum PriorityNotificationType | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：PriorityNotificationType； API声明：OTHER = 'OTHER' 差异内容：OTHER = 'OTHER' | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：PriorityNotificationType； API声明：PRIMARY_CONTACT = 'PRIMARY_CONTACT' 差异内容：PRIMARY_CONTACT = 'PRIMARY_CONTACT' | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：PriorityNotificationType； API声明：AT_ME = 'AT_ME' 差异内容：AT_ME = 'AT_ME' | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：PriorityNotificationType； API声明：URGENT_MESSAGE = 'URGENT_MESSAGE' 差异内容：URGENT_MESSAGE = 'URGENT_MESSAGE' | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：PriorityNotificationType； API声明：SCHEDULE_REMINDER = 'SCHEDULE_REMINDER' 差异内容：SCHEDULE_REMINDER = 'SCHEDULE_REMINDER' | api/@ohos.notificationManager.d.ts |
| 新增API | NA | 类名：NotificationFlags； API声明：bannerEnabled?: NotificationFlagStatus; 差异内容：bannerEnabled?: NotificationFlagStatus; | api/notification/notificationFlags.d.ts |
| 新增API | NA | 类名：NotificationFlags； API声明：lockScreenEnabled?: NotificationFlagStatus; 差异内容：lockScreenEnabled?: NotificationFlagStatus; | api/notification/notificationFlags.d.ts |
| 新增API | NA | 类名：NotificationRequest； API声明：priorityNotificationType?: notificationManager.PriorityNotificationType; 差异内容：priorityNotificationType?: notificationManager.PriorityNotificationType; | api/notification/notificationRequest.d.ts |
| 新增API | NA | 类名：NotificationRequest； API声明：overlayIcon?: image.PixelMap; 差异内容：overlayIcon?: image.PixelMap; | api/notification/notificationRequest.d.ts |
