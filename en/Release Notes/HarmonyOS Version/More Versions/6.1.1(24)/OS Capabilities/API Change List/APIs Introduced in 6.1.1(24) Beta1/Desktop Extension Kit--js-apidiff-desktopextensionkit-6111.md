---
title: "Desktop Extension Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-desktopextensionkit-6111
fileName: js-apidiff-desktopextensionkit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:11"
---
# Desktop Extension Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: StatusBarMenuAction; API declaration: menuCode?: string; Difference: NA | Class Name: StatusBarMenuAction; API declaration: menuCode?: string; Difference: 24 | api/@hms.pcService.statusBarManager.d.ts |
| Error code added | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; Difference: NA | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem): void; Difference: 1010710007 | api/@hms.pcService.statusBarManager.d.ts |
| Error code added | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; Difference: NA | Class Name: statusBarManager; API declaration: function addToStatusBar(context: common.Context, statusBarItem: StatusBarItem, callback: AsyncCallback<void>): void; Difference: 1010710007 | api/@hms.pcService.statusBarManager.d.ts |
| Error code added | Class Name: statusBarManager; API declaration: function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[]): void; Difference: NA | Class Name: statusBarManager; API declaration: function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[]): void; Difference: 1010710007 | api/@hms.pcService.statusBarManager.d.ts |
| Error code added | Class Name: statusBarManager; API declaration: function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[], callback: AsyncCallback<void>): void; Difference: NA | Class Name: statusBarManager; API declaration: function updateStatusBarMenu(context: common.Context, statusBarGroupMenus: StatusBarGroupMenu[], callback: AsyncCallback<void>): void; Difference: 1010710007 | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarMenuItem; API declaration: menuCode?: string; Difference: menuCode?: string; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarMenuItem; API declaration: options?: StatusBarMenuItemOptions; Difference: options?: StatusBarMenuItemOptions; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarSubMenuItem; API declaration: menuCode?: string; Difference: menuCode?: string; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarSubMenuItem; API declaration: options?: StatusBarMenuItemOptions; Difference: options?: StatusBarMenuItemOptions; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: statusBarManager; API declaration: interface StatusBarItemIcon Difference: interface StatusBarItemIcon | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: statusBarManager; API declaration: interface StatusBarMenuItemOptions Difference: interface StatusBarMenuItemOptions | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarMenuItemOptions; API declaration: icon?: StatusBarItemIcon; Difference: icon?: StatusBarItemIcon; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarMenuItemOptions; API declaration: selected?: boolean; Difference: selected?: boolean; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: StatusBarMenuItemOptions; API declaration: selectedIcon?: StatusBarItemIcon; Difference: selectedIcon?: StatusBarItemIcon; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: statusBarManager; API declaration: function updateStatusBarMenuItem(context: common.Context, item: StatusBarMenuItem): Promise<void>; Difference: function updateStatusBarMenuItem(context: common.Context, item: StatusBarMenuItem): Promise<void>; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name: statusBarManager; API declaration: function updateStatusBarSubMenuItem(context: common.Context, item: StatusBarSubMenuItem): Promise<void>; Difference: function updateStatusBarSubMenuItem(context: common.Context, item: StatusBarSubMenuItem): Promise<void>; | api/@hms.pcService.statusBarManager.d.ts |
