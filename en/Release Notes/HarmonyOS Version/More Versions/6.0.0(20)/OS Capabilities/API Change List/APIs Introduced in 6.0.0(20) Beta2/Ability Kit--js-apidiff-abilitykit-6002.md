---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-6002
fileName: js-apidiff-abilitykit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:09"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: AppServiceExtensionContext; API declaration: connectServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: want: Want, options: ConnectOptions | Class Name: AppServiceExtensionContext; API declaration: connectServiceExtensionAbility(want: Want, callback: ConnectOptions): number; Difference: want: Want, callback: ConnectOptions | api/application/AppServiceExtensionContext.d.ts |
| Function changed | Class Name: UIAbilityContext; API declaration: connectAppServiceExtensionAbility(want: Want, options: ConnectOptions): number; Difference: want: Want, options: ConnectOptions | Class Name: UIAbilityContext; API declaration: connectAppServiceExtensionAbility(want: Want, callback: ConnectOptions): number; Difference: want: Want, callback: ConnectOptions | api/application/UIAbilityContext.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace kioskManager Difference: declare namespace kioskManager | api/@ohos.app.ability.kioskManager.d.ts |
| API added | NA | Class Name: kioskManager; API declaration: function enterKioskMode(context: UIAbilityContext): Promise<void>; Difference: function enterKioskMode(context: UIAbilityContext): Promise<void>; | api/@ohos.app.ability.kioskManager.d.ts |
| API added | NA | Class Name: kioskManager; API declaration: function exitKioskMode(context: UIAbilityContext): Promise<void>; Difference: function exitKioskMode(context: UIAbilityContext): Promise<void>; | api/@ohos.app.ability.kioskManager.d.ts |
| API added | NA | Class Name: kioskManager; API declaration: export type KioskStatus = _KioskStatus; Difference: export type KioskStatus = _KioskStatus; | api/@ohos.app.ability.kioskManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare namespace shortcutManager Difference: declare namespace shortcutManager | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: shortcutManager; API declaration: function setShortcutVisibleForSelf(id: string, visible: boolean): Promise<void>; Difference: function setShortcutVisibleForSelf(id: string, visible: boolean): Promise<void>; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: shortcutManager; API declaration: function getAllShortcutInfoForSelf(): Promise<Array<ShortcutInfo>>; Difference: function getAllShortcutInfoForSelf(): Promise<Array<ShortcutInfo>>; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: shortcutManager; API declaration: export type ShortcutInfo = _ShortcutInfo; Difference: export type ShortcutInfo = _ShortcutInfo; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: shortcutManager; API declaration: export type ShortcutWant = _ShortcutWant; Difference: export type ShortcutWant = _ShortcutWant; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: shortcutManager; API declaration: export type ParameterItem = _ParameterItem; Difference: export type ParameterItem = _ParameterItem; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name: global; API declaration: export interface KioskStatus Difference: export interface KioskStatus | api/application/KioskStatus.d.ts |
| API added | NA | Class Name: KioskStatus; API declaration: isKioskMode: boolean; Difference: isKioskMode: boolean; | api/application/KioskStatus.d.ts |
| API added | NA | Class Name: KioskStatus; API declaration: kioskBundleName: string; Difference: kioskBundleName: string; | api/application/KioskStatus.d.ts |
| API added | NA | Class Name: KioskStatus; API declaration: kioskBundleUid: number; Difference: kioskBundleUid: number; | api/application/KioskStatus.d.ts |
| API added | NA | Class Name: global; API declaration: export interface ShortcutInfo Difference: export interface ShortcutInfo | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: id: string; Difference: id: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: moduleName?: string; Difference: moduleName?: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: hostAbility?: string; Difference: hostAbility?: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: icon?: string; Difference: icon?: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: iconId?: number; Difference: iconId?: number; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: label?: string; Difference: label?: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: labelId?: number; Difference: labelId?: number; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: wants?: Array<ShortcutWant>; Difference: wants?: Array<ShortcutWant>; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: appIndex: number; Difference: appIndex: number; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: sourceType: number; Difference: sourceType: number; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutInfo; API declaration: visible?: boolean; Difference: visible?: boolean; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: global; API declaration: export interface ShortcutWant Difference: export interface ShortcutWant | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutWant; API declaration: targetBundle: string; Difference: targetBundle: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutWant; API declaration: targetModule?: string; Difference: targetModule?: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutWant; API declaration: targetAbility: string; Difference: targetAbility: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ShortcutWant; API declaration: parameters?: Array<ParameterItem>; Difference: parameters?: Array<ParameterItem>; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: global; API declaration: export interface ParameterItem Difference: export interface ParameterItem | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ParameterItem; API declaration: key: string; Difference: key: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: ParameterItem; API declaration: value: string; Difference: value: string; | api/bundleManager/ShortcutInfo.d.ts |
| API added | NA | Class Name: abilityManager; API declaration: function restartSelfAtomicService(context: Context): void; Difference: function restartSelfAtomicService(context: Context): void; | api/@ohos.app.ability.abilityManager.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface FormIntentDecoratorInfo Difference: declare interface FormIntentDecoratorInfo | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: FormIntentDecoratorInfo; API declaration: formName: string; Difference: formName: string; | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: global; API declaration: export declare const InsightIntentForm: ((intentInfo: FormIntentDecoratorInfo) => ClassDecorator); Difference: export declare const InsightIntentForm: ((intentInfo: FormIntentDecoratorInfo) => ClassDecorator); | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface IntentEntityDecoratorInfo Difference: declare interface IntentEntityDecoratorInfo | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: IntentEntityDecoratorInfo; API declaration: entityCategory: string; Difference: entityCategory: string; | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: IntentEntityDecoratorInfo; API declaration: parameters?: Record<string, Object>; Difference: parameters?: Record<string, Object>; | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: global; API declaration: export declare const InsightIntentEntity: ((intentEntityInfo: IntentEntityDecoratorInfo) => ClassDecorator); Difference: export declare const InsightIntentEntity: ((intentEntityInfo: IntentEntityDecoratorInfo) => ClassDecorator); | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name: AbilityConstant; API declaration: const REASON_MESSAGE_DESKTOP_SHORTCUT = 'ReasonMessage_DesktopShortcut'; Difference: const REASON_MESSAGE_DESKTOP_SHORTCUT = 'ReasonMessage_DesktopShortcut'; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: contextConstant; API declaration: export enum Scenarios Difference: export enum Scenarios | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name: Scenarios; API declaration: SCENARIO_MOVE_MISSION_TO_FRONT = 0x00000001 Difference: SCENARIO_MOVE_MISSION_TO_FRONT = 0x00000001 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name: Scenarios; API declaration: SCENARIO_SHOW_ABILITY = 0x00000002 Difference: SCENARIO_SHOW_ABILITY = 0x00000002 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name: Scenarios; API declaration: SCENARIO_BACK_TO_CALLER_ABILITY_WITH_RESULT = 0x00000004 Difference: SCENARIO_BACK_TO_CALLER_ABILITY_WITH_RESULT = 0x00000004 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name: Params; API declaration: ABILITY_UNIFIED_DATA_KEY = 'ohos.param.ability.udKey' Difference: ABILITY_UNIFIED_DATA_KEY = 'ohos.param.ability.udKey' | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: Params; API declaration: ATOMIC_SERVICE_SHARE_ROUTER = 'ohos.params.atomicservice.shareRouter' Difference: ATOMIC_SERVICE_SHARE_ROUTER = 'ohos.params.atomicservice.shareRouter' | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: DISTRIBUTED = 28 Difference: DISTRIBUTED = 28 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: launcherBundleManager; API declaration: export type ShortcutInfo = _ShortcutInfo; Difference: export type ShortcutInfo = _ShortcutInfo; | api/@ohos.bundle.launcherBundleManager.d.ts |
| API added | NA | Class Name: launcherBundleManager; API declaration: export type ShortcutWant = _ShortcutWant; Difference: export type ShortcutWant = _ShortcutWant; | api/@ohos.bundle.launcherBundleManager.d.ts |
| API added | NA | Class Name: launcherBundleManager; API declaration: export type ParameterItem = _ParameterItem; Difference: export type ParameterItem = _ParameterItem; | api/@ohos.bundle.launcherBundleManager.d.ts |
| API deleted | Class Name: Configuration; API declaration: locale?: Intl.Locale; Difference: locale?: Intl.Locale; | NA | api/@ohos.app.ability.Configuration.d.ts |
| API deleted | Class Name: IntentDecoratorInfo; API declaration: example?: string; Difference: example?: string; | NA | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.kioskManager.d.ts Difference: AbilityKit | api/@ohos.app.ability.kioskManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.bundle.shortcutManager.d.ts Difference: AbilityKit | api/@ohos.bundle.shortcutManager.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\KioskStatus.d.ts Difference: AbilityKit | api/application/KioskStatus.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\bundleManager\ShortcutInfo.d.ts Difference: AbilityKit | api/bundleManager/ShortcutInfo.d.ts |
| API updated to support for atomic services | Class Name: global; API declaration: declare namespace abilityManager Difference: NA | Class Name: global; API declaration: declare namespace abilityManager Difference: atomicservice | api/@ohos.app.ability.abilityManager.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: AppServiceExtensionContext; API declaration: startAbility(want: Want, options?: StartOptions): Promise<void>; Difference: startAbility(want: Want, options?: StartOptions): Promise<void>; | api/application/AppServiceExtensionContext.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbilityContext; API declaration: setOnNewWantSkipScenarios(scenarios: number): Promise<void>; Difference: setOnNewWantSkipScenarios(scenarios: number): Promise<void>; | api/application/UIAbilityContext.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbility; API declaration: onWillForeground(): void; Difference: onWillForeground(): void; | api/@ohos.app.ability.UIAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbility; API declaration: onDidForeground(): void; Difference: onDidForeground(): void; | api/@ohos.app.ability.UIAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbility; API declaration: onWillBackground(): void; Difference: onWillBackground(): void; | api/@ohos.app.ability.UIAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: UIAbility; API declaration: onDidBackground(): void; Difference: onDidBackground(): void; | api/@ohos.app.ability.UIAbility.d.ts |
