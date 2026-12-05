---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-6003
fileName: js-apidiff-abilitykit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:09"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare enum FailureCode Difference: declare enum FailureCode | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: FailureCode; API declaration: FAILURE_CODE_SYSTEM_MALFUNCTION = 0 Difference: FAILURE_CODE_SYSTEM_MALFUNCTION = 0 | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: FailureCode; API declaration: FAILURE_CODE_USER_CANCEL = 1 Difference: FAILURE_CODE_USER_CANCEL = 1 | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: FailureCode; API declaration: FAILURE_CODE_USER_REFUSE = 2 Difference: FAILURE_CODE_USER_REFUSE = 2 | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: global; API declaration: declare class CompletionHandlerForAtomicService Difference: declare class CompletionHandlerForAtomicService | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: CompletionHandlerForAtomicService; API declaration: onAtomicServiceRequestSuccess(appId: string): void; Difference: onAtomicServiceRequestSuccess(appId: string): void; | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: CompletionHandlerForAtomicService; API declaration: onAtomicServiceRequestFailure(appId: string, failureCode: FailureCode, failureMessage: string): void; Difference: onAtomicServiceRequestFailure(appId: string, failureCode: FailureCode, failureMessage: string): void; | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| API added | NA | Class Name: LaunchReason; API declaration: PRELOAD = 11 Difference: PRELOAD = 11 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: application; API declaration: export function promoteCurrentToCandidateMasterProcess(insertToHead: boolean): Promise<void>; Difference: export function promoteCurrentToCandidateMasterProcess(insertToHead: boolean): Promise<void>; | api/@ohos.app.ability.application.d.ts |
| API added | NA | Class Name: application; API declaration: export function demoteCurrentFromCandidateMasterProcess(): Promise<void>; Difference: export function demoteCurrentFromCandidateMasterProcess(): Promise<void>; | api/@ohos.app.ability.application.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.CompletionHandlerForAtomicService.d.ts Difference: AbilityKit | api/@ohos.app.ability.CompletionHandlerForAtomicService.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: AtomicServiceOptions; API declaration: completionHandlerForAtomicService?: CompletionHandlerForAtomicService; Difference: completionHandlerForAtomicService?: CompletionHandlerForAtomicService; | api/@ohos.app.ability.AtomicServiceOptions.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: StartOptions; API declaration: hideStartWindow?: boolean; Difference: hideStartWindow?: boolean; | api/@ohos.app.ability.StartOptions.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: StartOptions; API declaration: windowCreateParams?: window.WindowCreateParams; Difference: windowCreateParams?: window.WindowCreateParams; | api/@ohos.app.ability.StartOptions.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ApplicationInfo; API declaration: readonly cloudStructuredDataSyncEnabled?: boolean; Difference: readonly cloudStructuredDataSyncEnabled?: boolean; | api/bundleManager/ApplicationInfo.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class AbilityStageContext Difference: export default class AbilityStageContext | Class Name: global; API declaration: declare class AbilityStageContext Difference: NA | api/application/AbilityStageContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class ApplicationContext Difference: export default class ApplicationContext | Class Name: global; API declaration: declare class ApplicationContext Difference: NA | api/application/ApplicationContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class ExtensionContext Difference: export default class ExtensionContext | Class Name: global; API declaration: declare class ExtensionContext Difference: NA | api/application/ExtensionContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class UIAbilityContext Difference: export default class UIAbilityContext | Class Name: global; API declaration: declare class UIAbilityContext Difference: NA | api/application/UIAbilityContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class UIExtensionContext Difference: export default class UIExtensionContext | Class Name: global; API declaration: declare class UIExtensionContext Difference: NA | api/application/UIExtensionContext.d.ts |
