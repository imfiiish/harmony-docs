---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-6011
fileName: js-apidiff-abilitykit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:09"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: AtManager; API declaration: requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference: NA | Class Name: AtManager; API declaration: requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference: 12100014 | api/@ohos.abilityAccessCtrl.d.ts |
| Error code deleted | Class Name: AtManager; API declaration: requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference: 12100010,401 | Class Name: AtManager; API declaration: requestPermissionOnSetting(context: Context, permissionList: Array<Permissions>): Promise<Array<GrantStatus>>; Difference: NA | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace autoStartupManager Difference: declare namespace autoStartupManager | api/@ohos.app.ability.autoStartupManager.d.ts |
| API added | NA | Class Name: autoStartupManager; API declaration: function getAutoStartupStatusForSelf(): Promise<boolean>; Difference: function getAutoStartupStatusForSelf(): Promise<boolean>; | api/@ohos.app.ability.autoStartupManager.d.ts |
| API added | NA | Class Name: global; API declaration: export type OnRequestSuccessFn = (name: string) => void; Difference: export type OnRequestSuccessFn = (name: string) => void; | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: global; API declaration: export type OnRequestFailureFn = (name: string, failureCode: AbilityStartFailureCode, failureMessage: string) => void; Difference: export type OnRequestFailureFn = (name: string, failureCode: AbilityStartFailureCode, failureMessage: string) => void; | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: global; API declaration: export class CompletionHandlerForAbilityStartCallback Difference: export class CompletionHandlerForAbilityStartCallback | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: CompletionHandlerForAbilityStartCallback; API declaration: onRequestSuccess?: OnRequestSuccessFn; Difference: onRequestSuccess?: OnRequestSuccessFn; | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: CompletionHandlerForAbilityStartCallback; API declaration: onRequestFailure?: OnRequestFailureFn; Difference: onRequestFailure?: OnRequestFailureFn; | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: global; API declaration: export enum AbilityStartFailureCode Difference: export enum AbilityStartFailureCode | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: AbilityStartFailureCode; API declaration: FAILURE_CODE_SYSTEM_MALFUNCTION = 0 Difference: FAILURE_CODE_SYSTEM_MALFUNCTION = 0 | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: AbilityStartFailureCode; API declaration: FAILURE_CODE_USER_CANCEL = 1 Difference: FAILURE_CODE_USER_CANCEL = 1 | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| API added | NA | Class Name: application; API declaration: export function exitMasterProcessRole(): Promise<void>; Difference: export function exitMasterProcessRole(): Promise<void>; | api/@ohos.app.ability.application.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function setDefaultErrorHandler(defaultHandler?: ErrorHandler): ErrorHandler; Difference: function setDefaultErrorHandler(defaultHandler?: ErrorHandler): ErrorHandler; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export type ErrorHandler = (errObject: Error) => void; Difference: export type ErrorHandler = (errObject: Error) => void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: WEB_NATIVE_MESSAGING = 32 Difference: WEB_NATIVE_MESSAGING = 32 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: FAULT_LOG = 33 Difference: FAULT_LOG = 33 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function cleanBundleCacheFilesForSelf(): Promise<void>; Difference: function cleanBundleCacheFilesForSelf(): Promise<void>; | api/@ohos.bundle.bundleManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.autoStartupManager.d.ts Difference: AbilityKit | api/@ohos.app.ability.autoStartupManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts Difference: AbilityKit | api/@ohos.app.ability.CompletionHandlerForAbilityStartCallback.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: AbilityStartCallback; API declaration: completionHandler?: CompletionHandlerForAbilityStartCallback; Difference: completionHandler?: CompletionHandlerForAbilityStartCallback; | api/application/AbilityStartCallback.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OpenLinkOptions; API declaration: completionHandler?: CompletionHandler; Difference: completionHandler?: CompletionHandler; | api/@ohos.app.ability.OpenLinkOptions.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OpenLinkOptions; API declaration: hideFailureTipDialog?: boolean; Difference: hideFailureTipDialog?: boolean; | api/@ohos.app.ability.OpenLinkOptions.d.ts |
