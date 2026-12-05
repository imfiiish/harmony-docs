---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6002
fileName: js-apidiff-backgroundtaskskit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:18"
---
# Background Tasks Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：backgroundProcessManager； API声明：export enum PowerSaveMode 差异内容：export enum PowerSaveMode | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| 新增API | NA | 类名：PowerSaveMode； API声明：EFFICIENCY_MODE = 1 差异内容：EFFICIENCY_MODE = 1 | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| 新增API | NA | 类名：PowerSaveMode； API声明：DEFAULT_MODE = 2 差异内容：DEFAULT_MODE = 2 | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| 新增API | NA | 类名：backgroundProcessManager； API声明：function setPowerSaveMode(pid: number, powerSaveMode: PowerSaveMode): Promise<void>; 差异内容：function setPowerSaveMode(pid: number, powerSaveMode: PowerSaveMode): Promise<void>; | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| 新增API | NA | 类名：backgroundProcessManager； API声明：function isPowerSaveMode(pid: number): Promise<boolean>; 差异内容：function isPowerSaveMode(pid: number): Promise<boolean>; | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
