---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-510
fileName: js-apidiff-abilitykit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:09"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace continueManager Difference: declare namespace continueManager | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: continueManager; API declaration: function on(type: 'prepareContinue', context: Context, callback: AsyncCallback<ContinueResultInfo>): void; Difference: function on(type: 'prepareContinue', context: Context, callback: AsyncCallback<ContinueResultInfo>): void; | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: continueManager; API declaration: function off(type: 'prepareContinue', context: Context, callback?: AsyncCallback<ContinueResultInfo>): void; Difference: function off(type: 'prepareContinue', context: Context, callback?: AsyncCallback<ContinueResultInfo>): void; | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: continueManager; API declaration: interface ContinueResultInfo Difference: interface ContinueResultInfo | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: ContinueResultInfo; API declaration: resultState: ContinueStateCode; Difference: resultState: ContinueStateCode; | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: ContinueResultInfo; API declaration: resultInfo?: string; Difference: resultInfo?: string; | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: continueManager; API declaration: enum ContinueStateCode Difference: enum ContinueStateCode | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: ContinueStateCode; API declaration: SUCCESS = 0 Difference: SUCCESS = 0 | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: ContinueStateCode; API declaration: SYSTEM_ERROR Difference: SYSTEM_ERROR | api/@ohos.app.ability.continueManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace launcherBundleManager Difference: declare namespace launcherBundleManager | api/@ohos.bundle.launcherBundleManager.d.ts |
| API added | NA | Class Name: launcherBundleManager; API declaration: function getLauncherAbilityInfoSync(bundleName: string, userId: number): Array<LauncherAbilityInfo>; Difference: function getLauncherAbilityInfoSync(bundleName: string, userId: number): Array<LauncherAbilityInfo>; | api/@ohos.bundle.launcherBundleManager.d.ts |
| API added | NA | Class Name: launcherBundleManager; API declaration: export type LauncherAbilityInfo = _LauncherAbilityInfo; Difference: export type LauncherAbilityInfo = _LauncherAbilityInfo; | api/@ohos.bundle.launcherBundleManager.d.ts |
| API added | NA | Class Name: global; API declaration: export interface LauncherAbilityInfo Difference: export interface LauncherAbilityInfo | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly applicationInfo: ApplicationInfo; Difference: readonly applicationInfo: ApplicationInfo; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly elementName: ElementName; Difference: readonly elementName: ElementName; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly labelId: number; Difference: readonly labelId: number; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly iconId: number; Difference: readonly iconId: number; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly userId: number; Difference: readonly userId: number; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: LauncherAbilityInfo; API declaration: readonly installTime: number; Difference: readonly installTime: number; | api/bundleManager/LauncherAbilityInfo.d.ts |
| API added | NA | Class Name: screenLockFileManager; API declaration: export enum KeyStatus Difference: export enum KeyStatus | api/@ohos.ability.screenLockFileManager.d.ts |
| API added | NA | Class Name: KeyStatus; API declaration: KEY_NOT_EXIST = -2 Difference: KEY_NOT_EXIST = -2 | api/@ohos.ability.screenLockFileManager.d.ts |
| API added | NA | Class Name: KeyStatus; API declaration: KEY_RELEASED = -1 Difference: KEY_RELEASED = -1 | api/@ohos.ability.screenLockFileManager.d.ts |
| API added | NA | Class Name: KeyStatus; API declaration: KEY_EXIST = 0 Difference: KEY_EXIST = 0 | api/@ohos.ability.screenLockFileManager.d.ts |
| API added | NA | Class Name: screenLockFileManager; API declaration: function queryAppKeyState(): KeyStatus; Difference: function queryAppKeyState(): KeyStatus; | api/@ohos.ability.screenLockFileManager.d.ts |
| API added | NA | Class Name: abilityAccessCtrl; API declaration: export enum PermissionStateChangeType Difference: export enum PermissionStateChangeType | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: PermissionStateChangeType; API declaration: PERMISSION_REVOKED_OPER = 0 Difference: PERMISSION_REVOKED_OPER = 0 | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: PermissionStateChangeType; API declaration: PERMISSION_GRANTED_OPER = 1 Difference: PERMISSION_GRANTED_OPER = 1 | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: abilityAccessCtrl; API declaration: interface PermissionStateChangeInfo Difference: interface PermissionStateChangeInfo | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: PermissionStateChangeInfo; API declaration: change: PermissionStateChangeType; Difference: change: PermissionStateChangeType; | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: PermissionStateChangeInfo; API declaration: tokenID: number; Difference: tokenID: number; | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: PermissionStateChangeInfo; API declaration: permissionName: Permissions; Difference: permissionName: Permissions; | api/@ohos.abilityAccessCtrl.d.ts |
| API added | NA | Class Name: AbilityConstant; API declaration: export interface LastExitDetailInfo Difference: export interface LastExitDetailInfo | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: pid: number; Difference: pid: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: processName: string; Difference: processName: string; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: uid: number; Difference: uid: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: exitSubReason: number; Difference: exitSubReason: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: exitMsg: string; Difference: exitMsg: string; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: rss: number; Difference: rss: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: pss: number; Difference: pss: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: timestamp: number; Difference: timestamp: number; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitReason; API declaration: USER_REQUEST = 9 Difference: USER_REQUEST = 9 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: LastExitReason; API declaration: SIGNAL = 10 Difference: SIGNAL = 10 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: AbilityConstant; API declaration: export enum CollaborateResult Difference: export enum CollaborateResult | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: CollaborateResult; API declaration: ACCEPT = 0 Difference: ACCEPT = 0 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: CollaborateResult; API declaration: REJECT = 1 Difference: REJECT = 1 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function on(type: 'globalErrorOccurred', observer: GlobalObserver): void; Difference: function on(type: 'globalErrorOccurred', observer: GlobalObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function on(type: 'globalUnhandledRejectionDetected', observer: GlobalObserver): void; Difference: function on(type: 'globalUnhandledRejectionDetected', observer: GlobalObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function off(type: 'globalErrorOccurred', observer?: GlobalObserver): void; Difference: function off(type: 'globalErrorOccurred', observer?: GlobalObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function off(type: 'globalUnhandledRejectionDetected', observer?: GlobalObserver): void; Difference: function off(type: 'globalUnhandledRejectionDetected', observer?: GlobalObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export type GlobalObserver = (reason: GlobalError) => void; Difference: export type GlobalObserver = (reason: GlobalError) => void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export interface GlobalError Difference: export interface GlobalError | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: GlobalError; API declaration: instanceName: string; Difference: instanceName: string; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: GlobalError; API declaration: instanceType: InstanceType; Difference: instanceType: InstanceType; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export enum InstanceType Difference: export enum InstanceType | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: InstanceType; API declaration: MAIN = 0 Difference: MAIN = 0 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: InstanceType; API declaration: WORKER = 1 Difference: WORKER = 1 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: InstanceType; API declaration: TASKPOOL = 2 Difference: TASKPOOL = 2 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: InstanceType; API declaration: CUSTOM = 3 Difference: CUSTOM = 3 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function on(type: 'freeze', observer: FreezeObserver): void; Difference: function on(type: 'freeze', observer: FreezeObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function off(type: 'freeze', observer?: FreezeObserver): void; Difference: function off(type: 'freeze', observer?: FreezeObserver): void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export type FreezeObserver = () => void; Difference: export type FreezeObserver = () => void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: Params; API declaration: LAUNCH_REASON_MESSAGE = 'ohos.params.launchReasonMessage' Difference: LAUNCH_REASON_MESSAGE = 'ohos.params.launchReasonMessage' | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: Flags; API declaration: FLAG_ABILITY_ON_COLLABORATE = 0x00002000 Difference: FLAG_ABILITY_ON_COLLABORATE = 0x00002000 | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: FENCE = 24 Difference: FENCE = 24 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: ASSET_ACCELERATION = 26 Difference: ASSET_ACCELERATION = 26 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: FORM_EDIT = 27 Difference: FORM_EDIT = 27 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function getSignatureInfo(uid: number): SignatureInfo; Difference: function getSignatureInfo(uid: number): SignatureInfo; | api/@ohos.bundle.bundleManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.continueManager.d.ts Difference: AbilityKit | api/@ohos.app.ability.continueManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.bundle.launcherBundleManager.d.ts Difference: AbilityKit | api/@ohos.bundle.launcherBundleManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\bundleManager\LauncherAbilityInfo.d.ts Difference: AbilityKit | api/bundleManager/LauncherAbilityInfo.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PermissionRequestResult; API declaration: errorReasons?: Array<number>; Difference: errorReasons?: Array<number>; | api/security/PermissionRequestResult.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbilityContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; | api/application/UIAbilityContext.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbility; API declaration: onCollaborate(wantParam: Record<string, Object>): AbilityConstant.CollaborateResult; Difference: onCollaborate(wantParam: Record<string, Object>): AbilityConstant.CollaborateResult; | api/@ohos.app.ability.UIAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIExtensionContentSession; API declaration: loadContentByName(name: string, storage?: LocalStorage): void; Difference: loadContentByName(name: string, storage?: LocalStorage): void; | api/@ohos.app.ability.UIExtensionContentSession.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Context; API declaration: processName: string; Difference: processName: string; | api/application/Context.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Context; API declaration: createAreaModeContext(areaMode: contextConstant.AreaMode): Context; Difference: createAreaModeContext(areaMode: contextConstant.AreaMode): Context; | api/application/Context.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIExtensionContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; | api/application/UIExtensionContext.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AtManager; API declaration: on(type: 'selfPermissionStateChange', permissionList: Array<Permissions>, callback: Callback<PermissionStateChangeInfo>): void; Difference: on(type: 'selfPermissionStateChange', permissionList: Array<Permissions>, callback: Callback<PermissionStateChangeInfo>): void; | api/@ohos.abilityAccessCtrl.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: AtManager; API declaration: off(type: 'selfPermissionStateChange', permissionList: Array<Permissions>, callback?: Callback<PermissionStateChangeInfo>): void; Difference: off(type: 'selfPermissionStateChange', permissionList: Array<Permissions>, callback?: Callback<PermissionStateChangeInfo>): void; | api/@ohos.abilityAccessCtrl.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LaunchParam; API declaration: launchReasonMessage?: string; Difference: launchReasonMessage?: string; | api/@ohos.app.ability.AbilityConstant.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LaunchParam; API declaration: lastExitDetailInfo?: LastExitDetailInfo; Difference: lastExitDetailInfo?: LastExitDetailInfo; | api/@ohos.app.ability.AbilityConstant.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ExecuteResult; API declaration: uris?: Array<string>; Difference: uris?: Array<string>; | api/@ohos.app.ability.insightIntent.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ExecuteResult; API declaration: flags?: number; Difference: flags?: number; | api/@ohos.app.ability.insightIntent.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BundleInfo; API declaration: readonly firstInstallTime?: number; Difference: readonly firstInstallTime?: number; | api/bundleManager/BundleInfo.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Metadata; API declaration: readonly valueId?: number; Difference: readonly valueId?: number; | api/bundleManager/Metadata.d.ts |
