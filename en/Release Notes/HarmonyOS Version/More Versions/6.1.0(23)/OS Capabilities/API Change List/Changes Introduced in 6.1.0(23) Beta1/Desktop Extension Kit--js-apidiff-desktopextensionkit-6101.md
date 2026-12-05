---
title: "Desktop Extension Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-desktopextensionkit-6101
fileName: js-apidiff-desktopextensionkit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Desktop Extension Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: quickBarManager; API declaration: interface QuickBarGroup Difference: interface QuickBarGroup | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickBarGroup; API declaration: groupKey: string; Difference: groupKey: string; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: QuickBarGroup; API declaration: groupIcon: image.PixelMap; Difference: groupIcon: image.PixelMap; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function addQuickBarGroup(context: common.Context, group: QuickBarGroup): Promise<void>; Difference: function addQuickBarGroup(context: common.Context, group: QuickBarGroup): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function deleteQuickBarGroup(context: common.Context, groupKey: string): Promise<void>; Difference: function deleteQuickBarGroup(context: common.Context, groupKey: string): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function getQuickBarGroups(context: common.Context): Promise<QuickBarGroup[]>; Difference: function getQuickBarGroups(context: common.Context): Promise<QuickBarGroup[]>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name: quickBarManager; API declaration: function setWindowToGroup(context: common.Context, windowid: string, groupKey?: string): Promise<void>; Difference: function setWindowToGroup(context: common.Context, windowid: string, groupKey?: string): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
