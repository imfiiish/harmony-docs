---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-7001
fileName: js-apidiff-abilitykit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:04"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：declare namespace scriptManager Difference：declare namespace scriptManager | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：scriptManager； API declaration：interface ArkTSScriptInfo Difference：interface ArkTSScriptInfo | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ArkTSScriptInfo； API declaration：readonly requestCode: string; Difference：readonly requestCode: string; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ArkTSScriptInfo； API declaration：readonly context: Context; Difference：readonly context: Context; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：scriptManager； API declaration：interface ExecuteResult Difference：interface ExecuteResult | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ExecuteResult； API declaration：code: number; Difference：code: number; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ExecuteResult； API declaration：result?: Record<string, Object>; Difference：result?: Record<string, Object>; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ExecuteResult； API declaration：uris?: Array<string>; Difference：uris?: Array<string>; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：ExecuteResult； API declaration：flags?: number; Difference：flags?: number; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：scriptManager； API declaration：function completeArkTSScriptInApp(context: Context, requestCode: string, result: ExecuteResult): Promise<void>; Difference：function completeArkTSScriptInApp(context: Context, requestCode: string, result: ExecuteResult): Promise<void>; | api/@ohos.app.ability.scriptManager.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace agentConstant Difference：declare namespace agentConstant | api/@ohos.app.agent.agentConstant.d.ts |
| API added | NA | Class Name：agentConstant； API declaration：export enum AgentCardType Difference：export enum AgentCardType | api/@ohos.app.agent.agentConstant.d.ts |
| API added | NA | Class Name：AgentCardType； API declaration：APP = 0 Difference：APP = 0 | api/@ohos.app.agent.agentConstant.d.ts |
| API added | NA | Class Name：AgentCardType； API declaration：ATOMIC_SERVICE = 1 Difference：ATOMIC_SERVICE = 1 | api/@ohos.app.agent.agentConstant.d.ts |
| API added | NA | Class Name：global； API declaration：declare namespace skillManager Difference：declare namespace skillManager | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：export enum SkillInfoFlag Difference：export enum SkillInfoFlag | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：SkillInfoFlag； API declaration：GET_SKILL_INFO_DEFAULT = 0x00000000 Difference：GET_SKILL_INFO_DEFAULT = 0x00000000 | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：SkillInfoFlag； API declaration：GET_SKILL_INFO_WITH_DESCRIPTION = 0x00000001 Difference：GET_SKILL_INFO_WITH_DESCRIPTION = 0x00000001 | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：SkillInfoFlag； API declaration：GET_SKILL_INFO_WITH_SRC_ENTRIES = 0x00000002 Difference：GET_SKILL_INFO_WITH_SRC_ENTRIES = 0x00000002 | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：SkillInfoFlag； API declaration：GET_SKILL_INFO_WITH_PERMISSIONS = 0x00000004 Difference：GET_SKILL_INFO_WITH_PERMISSIONS = 0x00000004 | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：SkillInfoFlag； API declaration：GET_SKILL_INFO_WITH_REQUEST_PERMISSIONS = 0x00000008 Difference：GET_SKILL_INFO_WITH_REQUEST_PERMISSIONS = 0x00000008 | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：function getSkillInfoForSelf(moduleName: string, skillName: string, flags: number): Promise<SkillInfo>; Difference：function getSkillInfoForSelf(moduleName: string, skillName: string, flags: number): Promise<SkillInfo>; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：function getSkillInfosForSelf(flags: number): Promise<Array<SkillInfo>>; Difference：function getSkillInfosForSelf(flags: number): Promise<Array<SkillInfo>>; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：function getSkillInfo(bundleName: string, moduleName: string, skillName: string, flags: number, userId?: number): Promise<SkillInfo>; Difference：function getSkillInfo(bundleName: string, moduleName: string, skillName: string, flags: number, userId?: number): Promise<SkillInfo>; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：function getSkillInfos(bundleName: string, flags: number, userId?: number): Promise<Array<SkillInfo>>; Difference：function getSkillInfos(bundleName: string, flags: number, userId?: number): Promise<Array<SkillInfo>>; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：function getAllSkillInfos(flags: number, userId?: number): Promise<Array<SkillInfo>>; Difference：function getAllSkillInfos(flags: number, userId?: number): Promise<Array<SkillInfo>>; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：export type SkillInfo = _SkillInfo; Difference：export type SkillInfo = _SkillInfo; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：skillManager； API declaration：export type SkillType = _SkillType; Difference：export type SkillType = _SkillType; | api/@ohos.bundle.skillManager.d.ts |
| API added | NA | Class Name：global； API declaration：export interface SkillInfo Difference：export interface SkillInfo | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly bundleName: string; Difference：readonly bundleName: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly moduleName: string; Difference：readonly moduleName: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly skillName: string; Difference：readonly skillName: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly skillType: SkillType; Difference：readonly skillType: SkillType; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly skillPath: string; Difference：readonly skillPath: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly abilityName: string; Difference：readonly abilityName: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly versionCode: number; Difference：readonly versionCode: number; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly description?: string; Difference：readonly description?: string; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly srcEntries?: Array<string>; Difference：readonly srcEntries?: Array<string>; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly permissions?: Array<string>; Difference：readonly permissions?: Array<string>; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillInfo； API declaration：readonly requestPermissions?: Array<string>; Difference：readonly requestPermissions?: Array<string>; | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：global； API declaration：export enum SkillType Difference：export enum SkillType | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillType； API declaration：APP_SKILL = 0 Difference：APP_SKILL = 0 | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：SkillType； API declaration：INDEPENDENT_SKILL = 1 Difference：INDEPENDENT_SKILL = 1 | api/bundleManager/SkillInfo.d.ts |
| API added | NA | Class Name：abilityManager； API declaration：function isEmbeddedUIExtensionSupported(): boolean; Difference：function isEmbeddedUIExtensionSupported(): boolean; | api/@ohos.app.ability.abilityManager.d.ts |
| API added | NA | Class Name：autoStartupManager； API declaration：function isAutoStartupSupported(): boolean; Difference：function isAutoStartupSupported(): boolean; | api/@ohos.app.ability.autoStartupManager.d.ts |
| API added | NA | Class Name：contextConstant； API declaration：export enum ContextType Difference：export enum ContextType | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：ContextType； API declaration：APPLICATION_CONTEXT = 0 Difference：APPLICATION_CONTEXT = 0 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：ContextType； API declaration：ABILITY_STAGE_CONTEXT = 1 Difference：ABILITY_STAGE_CONTEXT = 1 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：ContextType； API declaration：UIABILITY_CONTEXT = 2 Difference：UIABILITY_CONTEXT = 2 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：ContextType； API declaration：FORM_EXTENSION_CONTEXT = 3 Difference：FORM_EXTENSION_CONTEXT = 3 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：ContextType； API declaration：APP_SERVICE_EXTENSION_CONTEXT = 4 Difference：APP_SERVICE_EXTENSION_CONTEXT = 4 | api/@ohos.app.ability.contextConstant.d.ts |
| API added | NA | Class Name：errorManager； API declaration：function setDefaultFreezeObserver(defaultObserver?: FreezeObserver): FreezeObserver; Difference：function setDefaultFreezeObserver(defaultObserver?: FreezeObserver): FreezeObserver; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name：insightIntent； API declaration：enum QueryType Difference：enum QueryType | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：QueryType； API declaration：ALL = 'all' Difference：ALL = 'all' | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：QueryType； API declaration：BY_PROPERTY = 'byProperty' Difference：BY_PROPERTY = 'byProperty' | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：insightIntent； API declaration：interface QueryEntityParam Difference：interface QueryEntityParam | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：QueryEntityParam； API declaration：queryType: QueryType; Difference：queryType: QueryType; | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：QueryEntityParam； API declaration：parameters?: Record<string, Object>; Difference：parameters?: Record<string, Object>; | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：insightIntent； API declaration：abstract class AppIntentEntity Difference：abstract class AppIntentEntity | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：AppIntentEntity； API declaration：abstract onQueryEntity(params: QueryEntityParam): Promise<Array<T>>; Difference：abstract onQueryEntity(params: QueryEntityParam): Promise<Array<T>>; | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：AppIntentEntity； API declaration：displayName: string; Difference：displayName: string; | api/@ohos.app.ability.insightIntent.d.ts |
| API added | NA | Class Name：IntentEntityDecoratorInfo； API declaration：supportedQueryProperties?: string[]; Difference：supportedQueryProperties?: string[]; | api/@ohos.app.ability.InsightIntentDecorator.d.ts |
| API added | NA | Class Name：StartOptions； API declaration：splitRatio?: window.SplitRatioPreference; Difference：splitRatio?: window.SplitRatioPreference; | api/@ohos.app.ability.StartOptions.d.ts |
| API added | NA | Class Name：bundleManager； API declaration：function getInstalledBundleList(bundleFlags: number): Promise<Array<BundleInfo>>; Difference：function getInstalledBundleList(bundleFlags: number): Promise<Array<BundleInfo>>; | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name：bundleManager； API declaration：function getApplicationLabel(bundleName: string, appIndex: number): Promise<string>; Difference：function getApplicationLabel(bundleName: string, appIndex: number): Promise<string>; | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name：shortcutManager； API declaration：function isShortcutSupported(): boolean; Difference：function isShortcutSupported(): boolean; | api/@ohos.bundle.shortcutManager.d.ts |
| API added | NA | Class Name：AgentCard； API declaration：type?: agentConstant.AgentCardType; Difference：type?: agentConstant.AgentCardType; | api/application/AgentCard.d.ts |
| API added | NA | Class Name：Context； API declaration：isContextOf(contextType: contextConstant.ContextType): boolean; Difference：isContextOf(contextType: contextConstant.ContextType): boolean; | api/application/Context.d.ts |
| API added | NA | Class Name：ProcessInformation； API declaration：isPreload?: boolean; Difference：isPreload?: boolean; | api/application/ProcessInformation.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.app.ability.scriptManager.d.ts Difference：AbilityKit | api/@ohos.app.ability.scriptManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.app.agent.agentConstant.d.ts Difference：AbilityKit | api/@ohos.app.agent.agentConstant.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@ohos.bundle.skillManager.d.ts Difference：AbilityKit | api/@ohos.bundle.skillManager.d.ts |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api\bundleManager\SkillInfo.d.ts Difference：AbilityKit | api/bundleManager/SkillInfo.d.ts |
