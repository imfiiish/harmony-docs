---
title: "Notification Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-notificationkit-510
fileName: js-apidiff-notificationkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Notification Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: notificationManager; API declaration: function setBadgeNumber(badgeNumber: number, callback: AsyncCallback<void>): void; Difference: NA | Class Name: notificationManager; API declaration: function setBadgeNumber(badgeNumber: number, callback: AsyncCallback<void>): void; Difference: 801 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name: notificationManager; API declaration: function setBadgeNumber(badgeNumber: number): Promise<void>; Difference: NA | Class Name: notificationManager; API declaration: function setBadgeNumber(badgeNumber: number): Promise<void>; Difference: 801 | api/@ohos.notificationManager.d.ts |
| Error code added | Class Name: notificationManager; API declaration: function openNotificationSettings(context: UIAbilityContext): Promise<void>; Difference: NA | Class Name: notificationManager; API declaration: function openNotificationSettings(context: UIAbilityContext): Promise<void>; Difference: 801 | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function cancelAll(): Promise<void>; Difference: 401 | Class Name: notificationManager; API declaration: function cancelAll(): Promise<void>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function getSlots(): Promise<Array<NotificationSlot>>; Difference: 401 | Class Name: notificationManager; API declaration: function getSlots(): Promise<Array<NotificationSlot>>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function removeAllSlots(): Promise<void>; Difference: 401 | Class Name: notificationManager; API declaration: function removeAllSlots(): Promise<void>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function isNotificationEnabled(): Promise<boolean>; Difference: 401 | Class Name: notificationManager; API declaration: function isNotificationEnabled(): Promise<boolean>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function getActiveNotificationCount(): Promise<number>; Difference: 401 | Class Name: notificationManager; API declaration: function getActiveNotificationCount(): Promise<number>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function getActiveNotifications(): Promise<Array<NotificationRequest>>; Difference: 401 | Class Name: notificationManager; API declaration: function getActiveNotifications(): Promise<Array<NotificationRequest>>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function requestEnableNotification(): Promise<void>; Difference: 401 | Class Name: notificationManager; API declaration: function requestEnableNotification(): Promise<void>; Difference: NA | api/@ohos.notificationManager.d.ts |
| Error code deleted | Class Name: notificationManager; API declaration: function isDistributedEnabled(): Promise<boolean>; Difference: 401 | Class Name: notificationManager; API declaration: function isDistributedEnabled(): Promise<boolean>; Difference: NA | api/@ohos.notificationManager.d.ts |
| API added | NA | Class Name: global; API declaration: export interface NotificationIconButton Difference: export interface NotificationIconButton | api/notification/notificationContent.d.ts |
| Initial version changed | Class Name: notificationManager; API declaration: function isNotificationEnabled(callback: AsyncCallback<boolean>): void; Difference: 9 | Class Name: notificationManager; API declaration: function isNotificationEnabled(callback: AsyncCallback<boolean>): void; Difference: 11 | api/@ohos.notificationManager.d.ts |
| Initial version changed | Class Name: notificationManager; API declaration: function isNotificationEnabled(): Promise<boolean>; Difference: 9 | Class Name: notificationManager; API declaration: function isNotificationEnabled(): Promise<boolean>; Difference: 11 | api/@ohos.notificationManager.d.ts |
| Initial version changed | Class Name: global; API declaration: export enum NotificationFlagStatus Difference: 8 | Class Name: global; API declaration: export enum NotificationFlagStatus Difference: 11 | api/notification/notificationFlags.d.ts |
| Initial version changed | Class Name: NotificationFlagStatus; API declaration: TYPE_NONE = 0 Difference: 8 | Class Name: NotificationFlagStatus; API declaration: TYPE_NONE = 0 Difference: 11 | api/notification/notificationFlags.d.ts |
| Initial version changed | Class Name: NotificationFlagStatus; API declaration: TYPE_OPEN = 1 Difference: 8 | Class Name: NotificationFlagStatus; API declaration: TYPE_OPEN = 1 Difference: 11 | api/notification/notificationFlags.d.ts |
| Initial version changed | Class Name: NotificationFlagStatus; API declaration: TYPE_CLOSE = 2 Difference: 8 | Class Name: NotificationFlagStatus; API declaration: TYPE_CLOSE = 2 Difference: 11 | api/notification/notificationFlags.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: NotificationRequest; API declaration: updateOnly?: boolean; Difference: updateOnly?: boolean; | api/notification/notificationRequest.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface NotificationIconButton Difference: NA | Class Name: global; API declaration: Difference: export interface NotificationIconButton | api/notification/notificationContent.d.ts |
