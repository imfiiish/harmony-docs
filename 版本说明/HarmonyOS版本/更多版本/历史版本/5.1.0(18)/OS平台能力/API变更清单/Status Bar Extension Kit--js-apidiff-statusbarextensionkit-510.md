---
title: "Status Bar Extension Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-statusbarextensionkit-510
fileName: js-apidiff-statusbarextensionkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:22"
---
# Status Bar Extension Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：statusBarManager； API声明：function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; 差异内容：function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; | api/@hms.pcService.statusBarManager.d.ts |
| 新增API | NA | 类名：statusBarManager； API声明：function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; 差异内容：function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; | api/@hms.pcService.statusBarManager.d.ts |
| 删除同名函数 | 类名：statusBarManager； API声明：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem): void; 差异内容：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem): void; | 类名：global； API声明： 差异内容：NA | api/@hms.pcService.statusBarManager.d.ts |
| 删除同名函数 | 类名：statusBarManager； API声明：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem, callback: AsyncCallback<void>): void; 差异内容：function addToStatusBar(context: common.Context, statusbarItem: StatusBarItem, callback: AsyncCallback<void>): void; | 类名：global； API声明： 差异内容：NA | api/@hms.pcService.statusBarManager.d.ts |
