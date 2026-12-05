---
title: "Desktop Extension Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-desktopextensionkit-7002
fileName: js-apidiff-desktopextensionkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Desktop Extension Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：quickBarManager； API declaration：function setQuickBarCombineIcon(context: common.Context, combineIcon: image.PixelMap): Promise<void>; Difference：function setQuickBarCombineIcon(context: common.Context, combineIcon: image.PixelMap): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：quickBarManager； API declaration：function setQuickBarLayeredIcon(context: common.Context, foregroundIcon: image.PixelMap, backgroundIcon: image.PixelMap): Promise<void>; Difference：function setQuickBarLayeredIcon(context: common.Context, foregroundIcon: image.PixelMap, backgroundIcon: image.PixelMap): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：quickBarManager； API declaration：export enum ProgressState Difference：export enum ProgressState | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：ProgressState； API declaration：NO_PROGRESS = 0 Difference：NO_PROGRESS = 0 | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：ProgressState； API declaration：NORMAL = 1 Difference：NORMAL = 1 | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：ProgressState； API declaration：PAUSED = 2 Difference：PAUSED = 2 | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：ProgressState； API declaration：ERROR = 3 Difference：ERROR = 3 | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：quickBarManager； API declaration：function setProgressState(context: common.Context, state: ProgressState): Promise<void>; Difference：function setProgressState(context: common.Context, state: ProgressState): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：quickBarManager； API declaration：function setProgressValue(context: common.Context, completed: number, total: number): Promise<void>; Difference：function setProgressValue(context: common.Context, completed: number, total: number): Promise<void>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：quickBarManager； API declaration：function isQuickBarCapabilitySupported(context: common.Context): Promise<boolean>; Difference：function isQuickBarCapabilitySupported(context: common.Context): Promise<boolean>; | api/@hms.pcService.quickBarManager.d.ets |
| API added | NA | Class Name：statusBarManager； API declaration：function onIconHover(callback: Callback<emitter.EventData>): void; Difference：function onIconHover(callback: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name：statusBarManager； API declaration：function offIconHover(callback?: Callback<emitter.EventData>): void; Difference：function offIconHover(callback?: Callback<emitter.EventData>): void; | api/@hms.pcService.statusBarManager.d.ts |
| API added | NA | Class Name：statusBarManager； API declaration：function isStatusBarCapabilitySupported(context: common.Context): Promise<boolean>; Difference：function isStatusBarCapabilitySupported(context: common.Context): Promise<boolean>; | api/@hms.pcService.statusBarManager.d.ts |
