---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6003
fileName: js-apidiff-backgroundtaskskit-6003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta3引入的API"
updated: "2026-11-30 09:44:19"
---
# Background Tasks Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API模型切换 | 类名：global； API声明：export default class WorkSchedulerExtensionAbility 差异内容：stagemodelonly | 类名：global； API声明：declare class WorkSchedulerExtensionAbility 差异内容：NA | api/@ohos.WorkSchedulerExtensionAbility.d.ts |
| 新增API | NA | 类名：backgroundTaskManager； API声明：function getAllContinuousTasks(context: Context, includeSuspended: boolean): Promise<ContinuousTaskInfo[]>; 差异内容：function getAllContinuousTasks(context: Context, includeSuspended: boolean): Promise<ContinuousTaskInfo[]>; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
| 接口新增必选属性 | 类名：global； API声明： 差异内容：NA | 类名：ContinuousTaskInfo； API声明：suspendState: boolean; 差异内容：suspendState: boolean; | api/@ohos.resourceschedule.backgroundTaskManager.d.ts |
