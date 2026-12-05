---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-6111
fileName: js-apidiff-abilitykit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:08"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: declare namespace systemConfiguration Difference: declare namespace systemConfiguration | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnColorModeUpdatedFn = (colorMode: ConfigurationConstant.ColorMode) => void; Difference: type OnColorModeUpdatedFn = (colorMode: ConfigurationConstant.ColorMode) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnFontSizeScaleUpdatedFn = (fontSizeScale: number) => void; Difference: type OnFontSizeScaleUpdatedFn = (fontSizeScale: number) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnFontWeightScaleUpdatedFn = (fontWeightScale: number) => void; Difference: type OnFontWeightScaleUpdatedFn = (fontWeightScale: number) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnMCCUpdatedFn = (mcc: string) => void; Difference: type OnMCCUpdatedFn = (mcc: string) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnMNCUpdatedFn = (mnc: string) => void; Difference: type OnMNCUpdatedFn = (mnc: string) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnLanguageUpdatedFn = (language: string) => void; Difference: type OnLanguageUpdatedFn = (language: string) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnFontIdUpdatedFn = (fontId: string) => void; Difference: type OnFontIdUpdatedFn = (fontId: string) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnHasPointerDeviceUpdatedFn = (hasPointerDevice: boolean) => void; Difference: type OnHasPointerDeviceUpdatedFn = (hasPointerDevice: boolean) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: type OnLocaleUpdatedFn = (locale: string) => void; Difference: type OnLocaleUpdatedFn = (locale: string) => void; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: systemConfiguration; API declaration: interface UpdatedCallback Difference: interface UpdatedCallback | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onColorModeUpdated?: OnColorModeUpdatedFn; Difference: onColorModeUpdated?: OnColorModeUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onFontSizeScaleUpdated?: OnFontSizeScaleUpdatedFn; Difference: onFontSizeScaleUpdated?: OnFontSizeScaleUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onFontWeightScaleUpdated?: OnFontWeightScaleUpdatedFn; Difference: onFontWeightScaleUpdated?: OnFontWeightScaleUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onMCCUpdated?: OnMCCUpdatedFn; Difference: onMCCUpdated?: OnMCCUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onMNCUpdated?: OnMNCUpdatedFn; Difference: onMNCUpdated?: OnMNCUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onLanguageUpdated?: OnLanguageUpdatedFn; Difference: onLanguageUpdated?: OnLanguageUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onFontIdUpdated?: OnFontIdUpdatedFn; Difference: onFontIdUpdated?: OnFontIdUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onHasPointerDeviceUpdated?: OnHasPointerDeviceUpdatedFn; Difference: onHasPointerDeviceUpdated?: OnHasPointerDeviceUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: UpdatedCallback; API declaration: onLocaleUpdated?: OnLocaleUpdatedFn; Difference: onLocaleUpdated?: OnLocaleUpdatedFn; | api/@ohos.app.ability.systemConfiguration.d.ts |
| API added | NA | Class Name: global; API declaration: declare class AgentExtensionAbility Difference: declare class AgentExtensionAbility | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: context: AgentExtensionContext; Difference: context: AgentExtensionContext; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onCreate(want: Want): void; Difference: onCreate(want: Want): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onConnect(want: Want, proxy: AgentHostProxy): void; Difference: onConnect(want: Want, proxy: AgentHostProxy): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onData(proxy: AgentHostProxy, data: string): void; Difference: onData(proxy: AgentHostProxy, data: string): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onAuth(proxy: AgentHostProxy, handshakeData: string): void; Difference: onAuth(proxy: AgentHostProxy, handshakeData: string): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onDisconnect(want: Want, proxy: AgentHostProxy): void; Difference: onDisconnect(want: Want, proxy: AgentHostProxy): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: AgentExtensionAbility; API declaration: onDestroy(): void; Difference: onDestroy(): void; | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: declare class AgentUIExtensionAbility Difference: declare class AgentUIExtensionAbility | api/@ohos.app.agent.AgentUIExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentCard Difference: export interface AgentCard | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: agentId: string; Difference: agentId: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: name: string; Difference: name: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: description: string; Difference: description: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: provider?: AgentProvider; Difference: provider?: AgentProvider; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: version: string; Difference: version: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: documentationUrl?: string; Difference: documentationUrl?: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: capabilities?: AgentCapabilities; Difference: capabilities?: AgentCapabilities; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: defaultInputModes: Array<string>; Difference: defaultInputModes: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: defaultOutputModes: Array<string>; Difference: defaultOutputModes: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: skills: Array<AgentSkill>; Difference: skills: Array<AgentSkill>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: iconUrl: string; Difference: iconUrl: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: category: string; Difference: category: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: extension?: string; Difference: extension?: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCard; API declaration: appInfo: AgentAppInfo; Difference: appInfo: AgentAppInfo; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentProvider Difference: export interface AgentProvider | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentProvider; API declaration: organization: string; Difference: organization: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentProvider; API declaration: url: string; Difference: url: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentCapabilities Difference: export interface AgentCapabilities | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCapabilities; API declaration: streaming?: boolean; Difference: streaming?: boolean; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCapabilities; API declaration: pushNotifications?: boolean; Difference: pushNotifications?: boolean; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCapabilities; API declaration: stateTransitionHistory?: boolean; Difference: stateTransitionHistory?: boolean; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCapabilities; API declaration: extendedAgentCard?: boolean; Difference: extendedAgentCard?: boolean; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentCapabilities; API declaration: extension?: string; Difference: extension?: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentSkill Difference: export interface AgentSkill | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: id: string; Difference: id: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: name: string; Difference: name: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: description: string; Difference: description: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: tags: Array<string>; Difference: tags: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: examples?: Array<string>; Difference: examples?: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: inputModes?: Array<string>; Difference: inputModes?: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: outputModes?: Array<string>; Difference: outputModes?: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentSkill; API declaration: extension?: string; Difference: extension?: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentAppInfo Difference: export interface AgentAppInfo | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentAppInfo; API declaration: bundleName: string; Difference: bundleName: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentAppInfo; API declaration: moduleName: string; Difference: moduleName: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentAppInfo; API declaration: abilityName: string; Difference: abilityName: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentAppInfo; API declaration: deviceTypes?: Array<string>; Difference: deviceTypes?: Array<string>; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: AgentAppInfo; API declaration: minAppVersion?: string; Difference: minAppVersion?: string; | api/application/AgentCard.d.ts |
| API added | NA | Class Name: global; API declaration: declare class AgentExtensionContext Difference: declare class AgentExtensionContext | api/application/AgentExtensionContext.d.ts |
| API added | NA | Class Name: AgentExtensionContext; API declaration: agentCard: AgentCard; Difference: agentCard: AgentCard; | api/application/AgentExtensionContext.d.ts |
| API added | NA | Class Name: global; API declaration: export interface AgentHostProxy Difference: export interface AgentHostProxy | api/application/AgentHostProxy.d.ts |
| API added | NA | Class Name: AgentHostProxy; API declaration: sendData(data: string): void; Difference: sendData(data: string): void; | api/application/AgentHostProxy.d.ts |
| API added | NA | Class Name: AgentHostProxy; API declaration: authorize(handshakeData: string): void; Difference: authorize(handshakeData: string): void; | api/application/AgentHostProxy.d.ts |
| API added | NA | Class Name: LastExitDetailInfo; API declaration: killReason?: string; Difference: killReason?: string; | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: MemoryLevel; API declaration: MEMORY_LEVEL_UI_HIDDEN = 3 Difference: MEMORY_LEVEL_UI_HIDDEN = 3 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: MemoryLevel; API declaration: MEMORY_LEVEL_BACKGROUND_MODERATE = 4 Difference: MEMORY_LEVEL_BACKGROUND_MODERATE = 4 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: MemoryLevel; API declaration: MEMORY_LEVEL_BACKGROUND_LOW = 5 Difference: MEMORY_LEVEL_BACKGROUND_LOW = 5 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: MemoryLevel; API declaration: MEMORY_LEVEL_BACKGROUND_CRITICAL = 6 Difference: MEMORY_LEVEL_BACKGROUND_CRITICAL = 6 | api/@ohos.app.ability.AbilityConstant.d.ts |
| API added | NA | Class Name: RestartFlag; API declaration: RESTART_WHEN_CPP_CRASH = 0x0004 Difference: RESTART_WHEN_CPP_CRASH = 0x0004 | api/@ohos.app.ability.appRecovery.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentCard = _AgentCard; Difference: export type AgentCard = _AgentCard; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentProvider = _AgentProvider; Difference: export type AgentProvider = _AgentProvider; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentCapabilities = _AgentCapabilities; Difference: export type AgentCapabilities = _AgentCapabilities; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentSkill = _AgentSkill; Difference: export type AgentSkill = _AgentSkill; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentAppInfo = _AgentAppInfo; Difference: export type AgentAppInfo = _AgentAppInfo; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentHostProxy = _AgentHostProxy; Difference: export type AgentHostProxy = _AgentHostProxy; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: common; API declaration: export type AgentExtensionContext = _AgentExtensionContext; Difference: export type AgentExtensionContext = _AgentExtensionContext; | api/@ohos.app.ability.common.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export enum ResourceType Difference: export enum ResourceType | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: PSS_MEMORY = 1 Difference: PSS_MEMORY = 1 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: ION_MEMORY = 2 Difference: ION_MEMORY = 2 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: ASHMEM_MEMORY = 3 Difference: ASHMEM_MEMORY = 3 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: GPU_MEMORY = 4 Difference: GPU_MEMORY = 4 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: FD = 5 Difference: FD = 5 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ResourceType; API declaration: THREAD = 6 Difference: THREAD = 6 | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: function setDefaultResourceUsageObserver(defaultObserver?: ResourceUsageObserver): ResourceUsageObserver; Difference: function setDefaultResourceUsageObserver(defaultObserver?: ResourceUsageObserver): ResourceUsageObserver; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: errorManager; API declaration: export type ResourceUsageObserver = (resourceType: ResourceType, resourceSize: number, detailInfo?: Record<string, number>) => void; Difference: export type ResourceUsageObserver = (resourceType: ResourceType, resourceSize: number, detailInfo?: Record<string, number>) => void; | api/@ohos.app.ability.errorManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: SELECTION = 31 Difference: SELECTION = 31 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: AGENT = 37 Difference: AGENT = 37 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: AGENT_UI = 38 Difference: AGENT_UI = 38 | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: bundleManager; API declaration: function getLaunchWantForBundleSync(bundleName: string, userId?: number): Want; Difference: function getLaunchWantForBundleSync(bundleName: string, userId?: number): Want; | api/@ohos.bundle.bundleManager.d.ts |
| API added | NA | Class Name: AbilityStageContext; API declaration: launchElement?: ElementName; Difference: launchElement?: ElementName; | api/application/AbilityStageContext.d.ts |
| API added | NA | Class Name: ApplicationContext; API declaration: onSystemConfigurationUpdated(callback: systemConfiguration.UpdatedCallback): void; Difference: onSystemConfigurationUpdated(callback: systemConfiguration.UpdatedCallback): void; | api/application/ApplicationContext.d.ts |
| API added | NA | Class Name: ApplicationContext; API declaration: offSystemConfigurationUpdated(callback?: systemConfiguration.UpdatedCallback): void; Difference: offSystemConfigurationUpdated(callback?: systemConfiguration.UpdatedCallback): void; | api/application/ApplicationContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.ability.systemConfiguration.d.ts Difference: AbilityKit | api/@ohos.app.ability.systemConfiguration.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.agent.AgentExtensionAbility.d.ts Difference: AbilityKit | api/@ohos.app.agent.AgentExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.agent.AgentUIExtensionAbility.d.ts Difference: AbilityKit | api/@ohos.app.agent.AgentUIExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\AgentCard.d.ts Difference: AbilityKit | api/application/AgentCard.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\AgentExtensionContext.d.ts Difference: AbilityKit | api/application/AgentExtensionContext.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\AgentHostProxy.d.ts Difference: AbilityKit | api/application/AgentHostProxy.d.ts |
