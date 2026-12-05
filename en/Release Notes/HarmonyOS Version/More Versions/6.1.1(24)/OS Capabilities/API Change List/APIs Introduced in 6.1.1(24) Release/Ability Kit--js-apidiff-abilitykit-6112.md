---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-6112
fileName: js-apidiff-abilitykit-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:08"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: UIAbilityContext; API declaration: connectServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: NA | Class Name: UIAbilityContext; API declaration: connectServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: 16000012,16000013 | api/application/UIAbilityContext.d.ts |
| Error code added | Class Name: UIExtensionContext; API declaration: connectServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: NA | Class Name: UIExtensionContext; API declaration: connectServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: 16000012,16000013 | api/application/UIExtensionContext.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace hyperSnapManager Difference: declare namespace hyperSnapManager | api/@ohos.app.ability.hyperSnapManager.d.ts |
| API added | NA | Class Name: hyperSnapManager; API declaration: function setHyperSnapEnabled(enableFlag: boolean): void; Difference: function setHyperSnapEnabled(enableFlag: boolean): void; | api/@ohos.app.ability.hyperSnapManager.d.ts |
| API added | NA | Class Name: hyperSnapManager; API declaration: function requestRebuildHyperSnap(): void; Difference: function requestRebuildHyperSnap(): void; | api/@ohos.app.ability.hyperSnapManager.d.ts |
| API added | NA | Class Name: AbilityStage; API declaration: onLaunchFromHyperSnap(): void; Difference: onLaunchFromHyperSnap(): void; | api/@ohos.app.ability.AbilityStage.d.ts |
| API added | NA | Class Name: AbilityStage; API declaration: onAboutToCreateAbility(): void; Difference: onAboutToCreateAbility(): void; | api/@ohos.app.ability.AbilityStage.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.hyperSnapManager.d.ts Difference: AbilityKit | api/@ohos.app.ability.hyperSnapManager.d.ts |
