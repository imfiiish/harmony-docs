---
title: "Background Tasks Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-backgroundtaskskit-6002
fileName: js-apidiff-backgroundtaskskit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:11"
---
# Background Tasks Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: backgroundProcessManager; API declaration: export enum PowerSaveMode Difference: export enum PowerSaveMode | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| API added | NA | Class Name: PowerSaveMode; API declaration: EFFICIENCY_MODE = 1 Difference: EFFICIENCY_MODE = 1 | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| API added | NA | Class Name: PowerSaveMode; API declaration: DEFAULT_MODE = 2 Difference: DEFAULT_MODE = 2 | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| API added | NA | Class Name: backgroundProcessManager; API declaration: function setPowerSaveMode(pid: number, powerSaveMode: PowerSaveMode): Promise<void>; Difference: function setPowerSaveMode(pid: number, powerSaveMode: PowerSaveMode): Promise<void>; | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
| API added | NA | Class Name: backgroundProcessManager; API declaration: function isPowerSaveMode(pid: number): Promise<boolean>; Difference: function isPowerSaveMode(pid: number): Promise<boolean>; | api/@ohos.resourceschedule.backgroundProcessManager.d.ts |
