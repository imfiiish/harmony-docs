---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-7003
fileName: js-apidiff-abilitykit-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:04"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Syscap Changed | Class Name：systemConfiguration； API declaration：interface UpdatedCallback Difference：SystemCapability.Ability.AbilityRuntime.AbilityCore | Class Name：systemConfiguration； API declaration：interface UpdatedCallback Difference：SystemCapability.Ability.AbilityRuntime.Core | api/@ohos.app.ability.systemConfiguration.d.ts |
| Error code added | Class Name：AtManager； API declaration：requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference：NA | Class Name：AtManager； API declaration：requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference：12100010 | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace appMemoryOptimizer Difference：declare namespace appMemoryOptimizer | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| API added | NA | Class Name：appMemoryOptimizer； API declaration：function evictFilePages(fileNames: Array<string>): Promise<void>; Difference：function evictFilePages(fileNames: Array<string>): Promise<void>; | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| API added | NA | Class Name：appMemoryOptimizer； API declaration：function evictModuleFilePages(moduleNames: Array<string>): Promise<void>; Difference：function evictModuleFilePages(moduleNames: Array<string>): Promise<void>; | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| API added | NA | Class Name：AbilityStage； API declaration：onAboutToCreateAbilityAsync(): Promise<void>; Difference：onAboutToCreateAbilityAsync(): Promise<void>; | api/@ohos.app.ability.AbilityStage.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.app.ability.appMemoryOptimizer.d.ts Difference：AbilityKit | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
