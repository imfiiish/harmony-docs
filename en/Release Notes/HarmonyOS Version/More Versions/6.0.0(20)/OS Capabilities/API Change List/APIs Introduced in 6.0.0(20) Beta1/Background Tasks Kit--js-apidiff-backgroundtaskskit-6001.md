---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6001
fileName: js-apidiff-backgroundtaskskit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:11"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: reminderAgentManager; API declaration: function updateReminder(reminderId: number, reminderReq: ReminderRequest): Promise<void>; Difference: function updateReminder(reminderId: number, reminderReq: ReminderRequest): Promise<void>; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: reminderAgentManager; API declaration: export enum RingChannel Difference: export enum RingChannel | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: RingChannel; API declaration: RING_CHANNEL_ALARM = 0 Difference: RING_CHANNEL_ALARM = 0 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: RingChannel; API declaration: RING_CHANNEL_MEDIA = 1 Difference: RING_CHANNEL_MEDIA = 1 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: interface TransientTaskInfo Difference: interface TransientTaskInfo | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: TransientTaskInfo; API declaration: remainingQuota: number; Difference: remainingQuota: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: TransientTaskInfo; API declaration: transientTasks: DelaySuspendInfo[]; Difference: transientTasks: DelaySuspendInfo[]; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: interface ContinuousTaskActiveInfo Difference: interface ContinuousTaskActiveInfo | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskActiveInfo; API declaration: id: number; Difference: id: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: interface ContinuousTaskInfo Difference: interface ContinuousTaskInfo | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: abilityName: string; Difference: abilityName: string; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: uid: number; Difference: uid: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: pid: number; Difference: pid: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: isFromWebView: boolean; Difference: isFromWebView: boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: backgroundModes: string[]; Difference: backgroundModes: string[]; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: backgroundSubModes: string[]; Difference: backgroundSubModes: string[]; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: notificationId: number; Difference: notificationId: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: continuousTaskId: number; Difference: continuousTaskId: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: abilityId: number; Difference: abilityId: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: wantAgentBundleName: string; Difference: wantAgentBundleName: string; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: wantAgentAbilityName: string; Difference: wantAgentAbilityName: string; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: interface ContinuousTaskSuspendInfo Difference: interface ContinuousTaskSuspendInfo | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendInfo; API declaration: continuousTaskId: number; Difference: continuousTaskId: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendInfo; API declaration: suspendState: boolean; Difference: suspendState: boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendInfo; API declaration: suspendReason: ContinuousTaskSuspendReason; Difference: suspendReason: ContinuousTaskSuspendReason; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function getTransientTaskInfo(): Promise<TransientTaskInfo>; Difference: function getTransientTaskInfo(): Promise<TransientTaskInfo>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function getAllContinuousTasks(context: Context): Promise<ContinuousTaskInfo[]>; Difference: function getAllContinuousTasks(context: Context): Promise<ContinuousTaskInfo[]>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function on(type: 'continuousTaskSuspend', callback: Callback<ContinuousTaskSuspendInfo>): void; Difference: function on(type: 'continuousTaskSuspend', callback: Callback<ContinuousTaskSuspendInfo>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function off(type: 'continuousTaskSuspend', callback?: Callback<ContinuousTaskSuspendInfo>): void; Difference: function off(type: 'continuousTaskSuspend', callback?: Callback<ContinuousTaskSuspendInfo>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function on(type: 'continuousTaskActive', callback: Callback<ContinuousTaskActiveInfo>): void; Difference: function on(type: 'continuousTaskActive', callback: Callback<ContinuousTaskActiveInfo>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function off(type: 'continuousTaskActive', callback?: Callback<ContinuousTaskActiveInfo>): void; Difference: function off(type: 'continuousTaskActive', callback?: Callback<ContinuousTaskActiveInfo>): void; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: export enum ContinuousTaskSuspendReason Difference: export enum ContinuousTaskSuspendReason | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_DATA_TRANSFER_LOW_SPEED = 4 Difference: SYSTEM_SUSPEND_DATA_TRANSFER_LOW_SPEED = 4 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 Difference: SYSTEM_SUSPEND_AUDIO_PLAYBACK_NOT_USE_AVSESSION = 5 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_AUDIO_PLAYBACK_NOT_RUNNING = 6 Difference: SYSTEM_SUSPEND_AUDIO_PLAYBACK_NOT_RUNNING = 6 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_AUDIO_RECORDING_NOT_RUNNING = 7 Difference: SYSTEM_SUSPEND_AUDIO_RECORDING_NOT_RUNNING = 7 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_LOCATION_NOT_USED = 8 Difference: SYSTEM_SUSPEND_LOCATION_NOT_USED = 8 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_BLUETOOTH_NOT_USED = 9 Difference: SYSTEM_SUSPEND_BLUETOOTH_NOT_USED = 9 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_MULTI_DEVICE_NOT_USED = 10 Difference: SYSTEM_SUSPEND_MULTI_DEVICE_NOT_USED = 10 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_USED_ILLEGALLY = 11 Difference: SYSTEM_SUSPEND_USED_ILLEGALLY = 11 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskSuspendReason; API declaration: SYSTEM_SUSPEND_SYSTEM_LOAD_WARNING = 12 Difference: SYSTEM_SUSPEND_SYSTEM_LOAD_WARNING = 12 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ReminderRequest; API declaration: ringChannel?: RingChannel; Difference: ringChannel?: RingChannel; | api/@ohos.reminderAgentManager.d.ts |
