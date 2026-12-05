---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6011
fileName: js-apidiff-backgroundtaskskit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:11"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: global; API declaration: declare class WorkSchedulerExtensionAbility Difference: NA | Class Name: global; API declaration: declare class WorkSchedulerExtensionAbility Difference: stagemodelonly | api/@ohos.WorkSchedulerExtensionAbility.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function startBackgroundRunning(context: Context, request: ContinuousTaskRequest): Promise<ContinuousTaskNotification>; Difference: function startBackgroundRunning(context: Context, request: ContinuousTaskRequest): Promise<ContinuousTaskNotification>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function updateBackgroundRunning(context: Context, request: ContinuousTaskRequest): Promise<ContinuousTaskNotification>; Difference: function updateBackgroundRunning(context: Context, request: ContinuousTaskRequest): Promise<ContinuousTaskNotification>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function stopBackgroundRunning(context: Context, continuousTaskId: number): Promise<void>; Difference: function stopBackgroundRunning(context: Context, continuousTaskId: number): Promise<void>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: export class ContinuousTaskRequest Difference: export class ContinuousTaskRequest | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: backgroundTaskModes: BackgroundTaskMode[]; Difference: backgroundTaskModes: BackgroundTaskMode[]; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: backgroundTaskSubmodes: BackgroundTaskSubmode[]; Difference: backgroundTaskSubmodes: BackgroundTaskSubmode[]; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: wantAgent: WantAgent; Difference: wantAgent: WantAgent; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: combinedTaskNotification?: boolean; Difference: combinedTaskNotification?: boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: continuousTaskId?: number; Difference: continuousTaskId?: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskRequest; API declaration: isModeSupported(): boolean; Difference: isModeSupported(): boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: export enum BackgroundTaskMode Difference: export enum BackgroundTaskMode | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_DATA_TRANSFER = 1 Difference: MODE_DATA_TRANSFER = 1 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_AUDIO_PLAYBACK = 2 Difference: MODE_AUDIO_PLAYBACK = 2 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_AUDIO_RECORDING = 3 Difference: MODE_AUDIO_RECORDING = 3 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_LOCATION = 4 Difference: MODE_LOCATION = 4 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_BLUETOOTH_INTERACTION = 5 Difference: MODE_BLUETOOTH_INTERACTION = 5 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_MULTI_DEVICE_CONNECTION = 6 Difference: MODE_MULTI_DEVICE_CONNECTION = 6 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_VOIP = 8 Difference: MODE_VOIP = 8 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskMode; API declaration: MODE_TASK_KEEPING = 9 Difference: MODE_TASK_KEEPING = 9 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: export enum BackgroundTaskSubmode Difference: export enum BackgroundTaskSubmode | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskSubmode; API declaration: SUBMODE_CAR_KEY_NORMAL_NOTIFICATION = 1 Difference: SUBMODE_CAR_KEY_NORMAL_NOTIFICATION = 1 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskSubmode; API declaration: SUBMODE_NORMAL_NOTIFICATION = 2 Difference: SUBMODE_NORMAL_NOTIFICATION = 2 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskSubmode; API declaration: SUBMODE_LIVE_VIEW_NOTIFICATION = 3 Difference: SUBMODE_LIVE_VIEW_NOTIFICATION = 3 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
