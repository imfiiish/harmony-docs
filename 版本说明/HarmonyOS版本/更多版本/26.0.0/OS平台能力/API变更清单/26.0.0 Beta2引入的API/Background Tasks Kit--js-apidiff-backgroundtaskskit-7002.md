---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-7002
fileName: js-apidiff-backgroundtaskskit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:19"
---
# Background Tasks Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：ContinuousTaskRequest； API声明：requestAuthFromUserByDialog(context: Context, callback: Callback<UserAuthResult>): void; 差异内容：requestAuthFromUserByDialog(context: Context, callback: Callback<UserAuthResult>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| 新增API | NA | 类名：ContinuousTaskRequest； API声明：checkSpecialScenarioAuthResult(context: Context): Promise<UserAuthResult>; 差异内容：checkSpecialScenarioAuthResult(context: Context): Promise<UserAuthResult>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| 新增API | NA | 类名：reminderAgentManager； API声明：export enum TimeZoneType 差异内容：export enum TimeZoneType | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：TimeZoneType； API声明：DEFAULT = 0 差异内容：DEFAULT = 0 | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：TimeZoneType； API声明：FIXED_TIME_ZONE = 1 差异内容：FIXED_TIME_ZONE = 1 | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：TimeZoneType； API声明：SYSTEM_TIME_ZONE = 2 差异内容：SYSTEM_TIME_ZONE = 2 | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：reminderAgentManager； API声明：interface NotificationRequestProxy 差异内容：interface NotificationRequestProxy | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：NotificationRequestProxy； API声明：appMessageId?: string; 差异内容：appMessageId?: string; | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：NotificationRequestProxy； API声明：isAlertOnce?: boolean; 差异内容：isAlertOnce?: boolean; | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：ReminderRequest； API声明：fixedTimeZone?: TimeZoneType; 差异内容：fixedTimeZone?: TimeZoneType; | api/@ohos.reminderAgentManager.d.ts |
| 新增API | NA | 类名：ReminderRequest； API声明：notificationRequestProxy?: NotificationRequestProxy; 差异内容：notificationRequestProxy?: NotificationRequestProxy; | api/@ohos.reminderAgentManager.d.ts |
| 删除API | 类名：ContinuousTaskDetailedCancelReason； API声明：SYSTEM_CANCEL_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 差异内容：SYSTEM_CANCEL_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 | NA | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
