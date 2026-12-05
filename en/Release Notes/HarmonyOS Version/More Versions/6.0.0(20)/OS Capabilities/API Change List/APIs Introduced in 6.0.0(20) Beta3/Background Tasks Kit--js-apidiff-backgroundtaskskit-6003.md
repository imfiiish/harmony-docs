---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6003
fileName: js-apidiff-backgroundtaskskit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:11"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: global; API declaration: export default class WorkSchedulerExtensionAbility Difference: stagemodelonly | Class Name: global; API declaration: declare class WorkSchedulerExtensionAbility Difference: NA | api/@ohos.WorkSchedulerExtensionAbility.d.ts |
| API added | NA | Class Name: backgroundTaskManager; API declaration: function getAllContinuousTasks(context: Context, includeSuspended: boolean): Promise<ContinuousTaskInfo[]>; Difference: function getAllContinuousTasks(context: Context, includeSuspended: boolean): Promise<ContinuousTaskInfo[]>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ContinuousTaskInfo; API declaration: suspendState: boolean; Difference: suspendState: boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
