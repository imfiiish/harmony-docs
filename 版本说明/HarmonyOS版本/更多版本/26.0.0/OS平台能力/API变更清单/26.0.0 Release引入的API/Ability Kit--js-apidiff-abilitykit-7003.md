---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-abilitykit-7003
fileName: js-apidiff-abilitykit-7003
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Release引入的API"
updated: "2026-11-30 09:44:11"
---
# Ability Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| syscap变更 | 类名：systemConfiguration； API声明：interface UpdatedCallback 差异内容：SystemCapability.Ability.AbilityRuntime.AbilityCore | 类名：systemConfiguration； API声明：interface UpdatedCallback 差异内容：SystemCapability.Ability.AbilityRuntime.Core | api/@ohos.app.ability.systemConfiguration.d.ts |
| 新增错误码 | 类名：AtManager； API声明：requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; 差异内容：NA | 类名：AtManager； API声明：requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; 差异内容：12100010 | api/@ohos.abilityAccessCtrl.d.ts |
| 新增API | NA | 类名：global； API声明：declare namespace appMemoryOptimizer 差异内容：declare namespace appMemoryOptimizer | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| 新增API | NA | 类名：appMemoryOptimizer； API声明：function evictFilePages(fileNames: Array<string>): Promise<void>; 差异内容：function evictFilePages(fileNames: Array<string>): Promise<void>; | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| 新增API | NA | 类名：appMemoryOptimizer； API声明：function evictModuleFilePages(moduleNames: Array<string>): Promise<void>; 差异内容：function evictModuleFilePages(moduleNames: Array<string>): Promise<void>; | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
| 新增API | NA | 类名：AbilityStage； API声明：onAboutToCreateAbilityAsync(): Promise<void>; 差异内容：onAboutToCreateAbilityAsync(): Promise<void>; | api/@ohos.app.ability.AbilityStage.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@ohos.app.ability.appMemoryOptimizer.d.ts 差异内容：AbilityKit | api/@ohos.app.ability.appMemoryOptimizer.d.ts |
