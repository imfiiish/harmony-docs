---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-7002
fileName: js-apidiff-backgroundtaskskit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：ContinuousTaskRequest； API declaration：requestAuthFromUserByDialog(context: Context, callback: Callback<UserAuthResult>): void; Difference：requestAuthFromUserByDialog(context: Context, callback: Callback<UserAuthResult>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name：ContinuousTaskRequest； API declaration：checkSpecialScenarioAuthResult(context: Context): Promise<UserAuthResult>; Difference：checkSpecialScenarioAuthResult(context: Context): Promise<UserAuthResult>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name：reminderAgentManager； API declaration：export enum TimeZoneType Difference：export enum TimeZoneType | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：TimeZoneType； API declaration：DEFAULT = 0 Difference：DEFAULT = 0 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：TimeZoneType； API declaration：FIXED_TIME_ZONE = 1 Difference：FIXED_TIME_ZONE = 1 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：TimeZoneType； API declaration：SYSTEM_TIME_ZONE = 2 Difference：SYSTEM_TIME_ZONE = 2 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：reminderAgentManager； API declaration：interface NotificationRequestProxy Difference：interface NotificationRequestProxy | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：NotificationRequestProxy； API declaration：appMessageId?: string; Difference：appMessageId?: string; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：NotificationRequestProxy； API declaration：isAlertOnce?: boolean; Difference：isAlertOnce?: boolean; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：ReminderRequest； API declaration：fixedTimeZone?: TimeZoneType; Difference：fixedTimeZone?: TimeZoneType; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name：ReminderRequest； API declaration：notificationRequestProxy?: NotificationRequestProxy; Difference：notificationRequestProxy?: NotificationRequestProxy; | api/@ohos.reminderAgentManager.d.ts |
| API deleted | Class Name：ContinuousTaskDetailedCancelReason； API declaration：SYSTEM_CANCEL_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 Difference：SYSTEM_CANCEL_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 | NA | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
