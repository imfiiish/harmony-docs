---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6101
fileName: js-apidiff-backgroundtaskskit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:11"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: reminderAgentManager; API declaration: function cancelReminderOnDisplay(reminderId: number): Promise<void>; Difference: function cancelReminderOnDisplay(reminderId: number): Promise<void>; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: reminderAgentManager; API declaration: function subscribeReminderState(callback: Callback<Array<ReminderState>>): Promise<void>; Difference: function subscribeReminderState(callback: Callback<Array<ReminderState>>): Promise<void>; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: reminderAgentManager; API declaration: function unsubscribeReminderState(callback?: Callback<Array<ReminderState>>): Promise<void>; Difference: function unsubscribeReminderState(callback?: Callback<Array<ReminderState>>): Promise<void>; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: RingChannel; API declaration: RING_CHANNEL_NOTIFICATION = 2 Difference: RING_CHANNEL_NOTIFICATION = 2 | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: reminderAgentManager; API declaration: interface ReminderState Difference: interface ReminderState | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: ReminderState; API declaration: reminderId: number; Difference: reminderId: number; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: ReminderState; API declaration: buttonType: ActionButtonType; Difference: buttonType: ActionButtonType; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: ReminderState; API declaration: isMessageResent: boolean; Difference: isMessageResent: boolean; | api/@ohos.reminderAgentManager.d.ts |
| API added | NA | Class Name: backgroundProcessManager; API declaration: function getPowerSaveMode(pid: number): Promise<PowerSaveMode>; Difference: function getPowerSaveMode(pid: number): Promise<PowerSaveMode>; | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: bundleName?: string; Difference: bundleName?: string; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: ContinuousTaskInfo; API declaration: appIndex?: number; Difference: appIndex?: number; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| API added | NA | Class Name: BackgroundTaskSubmode; API declaration: SUBMODE_WORK_OUT_NORMAL_NOTIFICATION = 11 Difference: SUBMODE_WORK_OUT_NORMAL_NOTIFICATION = 11 | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
