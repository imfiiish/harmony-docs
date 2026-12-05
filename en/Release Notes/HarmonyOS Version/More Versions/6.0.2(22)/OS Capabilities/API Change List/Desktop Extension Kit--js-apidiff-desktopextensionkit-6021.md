---
title: "Desktop Extension Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-desktopextensionkit-6021
fileName: js-apidiff-desktopextensionkit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Desktop Extension Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; Difference: NA | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; Difference: 1010710005 | api/@hms.pcService.statusBarManager.d.ts |
| Error code added | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; Difference: NA | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; Difference: 1010710005 | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace quickBarManager Difference: declare namespace quickBarManager | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: interface QuickTask Difference: interface QuickTask | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTask; API declaration: readonly taskId: number; Difference: readonly taskId: number; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTask; API declaration: readonly categoryId: number; Difference: readonly categoryId: number; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTask; API declaration: taskInfo: QuickTaskInfo; Difference: taskInfo: QuickTaskInfo; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: interface QuickTaskInfo Difference: interface QuickTaskInfo | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: taskName: string; Difference: taskName: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: abilityName: string; Difference: abilityName: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: moduleName?: string; Difference: moduleName?: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: taskIcon?: image.PixelMap; Difference: taskIcon?: image.PixelMap; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: taskDetail?: string; Difference: taskDetail?: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickTaskInfo; API declaration: parameters?: ParameterItem[]; Difference: parameters?: ParameterItem[]; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: interface CustomCategory Difference: interface CustomCategory | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: CustomCategory; API declaration: readonly categoryId: number; Difference: readonly categoryId: number; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: CustomCategory; API declaration: categoryName: string; Difference: categoryName: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: interface ParameterItem Difference: interface ParameterItem | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: ParameterItem; API declaration: key: string; Difference: key: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: ParameterItem; API declaration: value: string; Difference: value: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function getCustomCategories(context: common.Context): Promise<CustomCategory[]>; Difference: function getCustomCategories(context: common.Context): Promise<CustomCategory[]>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function addCustomCategory(context: common.Context, categoryName: string): Promise<CustomCategory>; Difference: function addCustomCategory(context: common.Context, categoryName: string): Promise<CustomCategory>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function updateCustomCategory(context: common.Context, category: CustomCategory): Promise<void>; Difference: function updateCustomCategory(context: common.Context, category: CustomCategory): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function deleteCustomCategory(context: common.Context, categoryId: number): Promise<void>; Difference: function deleteCustomCategory(context: common.Context, categoryId: number): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function getTasksFromCategory(context: common.Context, categoryId: number): Promise<QuickTask[]>; Difference: function getTasksFromCategory(context: common.Context, categoryId: number): Promise<QuickTask[]>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function addQuickTask(context: common.Context, categoryId: number, taskInfo: QuickTaskInfo): Promise<QuickTask>; Difference: function addQuickTask(context: common.Context, categoryId: number, taskInfo: QuickTaskInfo): Promise<QuickTask>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function updateQuickTask(context: common.Context, task: QuickTask): Promise<void>; Difference: function updateQuickTask(context: common.Context, task: QuickTask): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function deleteQuickTask(context: common.Context, taskId: number): Promise<void>; Difference: function deleteQuickTask(context: common.Context, taskId: number): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: StatusBarItem; API declaration: hoverTips?: string; Difference: hoverTips?: string; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: statusBarManager; API declaration: function updateStatusBarHoverTips(context: common.Context, hoverTips: string): Promise<void>; Difference: function updateStatusBarHoverTips(context: common.Context, hoverTips: string): Promise<void>; | api/@hms.pcService.statusBarManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.pcService.quickBarManager.d.ets Difference: DesktopExtensionKit | api/@hms.pcService.quickBarManager.d.ets |
