---
title: "Status Bar Extension Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-statusbarextensionkit-b123sp18
fileName: js-apidiff-statusbarextensionkit-b123sp18
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.2(14) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# Status Bar Extension Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：statusBarManager； API声明：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem, callback: AsyncCallback<void>): void; 差异内容：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function removeFromStatusBar(context: common.Context, callback: AsyncCallback<void>): void; 差异内容：function removeFromStatusBar(context: common.Context, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: Array<StatusBarGroupMenu>, callback: AsyncCallback<void>): void; 差异内容：function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: Array<StatusBarGroupMenu>, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function updateQuickOperationHeight(context: common.Context, height: number, callback: AsyncCallback<void>): void; 差异内容：function updateQuickOperationHeight(context: common.Context, height: number, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function updateStatusBarIcon(context: common.Context, statusBarIcon: StatusBarIcon, callback: AsyncCallback<void>): void; 差异内容：function updateStatusBarIcon(context: common.Context, statusBarIcon: StatusBarIcon, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：StatusBarMenuAction； API声明：notifyOnly?: boolean; 差异内容：notifyOnly?: boolean; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：StatusBarMenuAction； API声明：menuCode?: string; 差异内容：menuCode?: string; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function on(type: 'statusBarIconClick', callback: Callback<emitter.EventData>): void; 差异内容：function on(type: 'statusBarIconClick', callback: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function off(type: 'statusBarIconClick', callback?: Callback<emitter.EventData>): void; 差异内容：function off(type: 'statusBarIconClick', callback?: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function on(type: 'rightMenuClick', callback: Callback<emitter.EventData>): void; 差异内容：function on(type: 'rightMenuClick', callback: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function off(type: 'rightMenuClick', callback?: Callback<emitter.EventData>): void; 差异内容：function off(type: 'rightMenuClick', callback?: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
