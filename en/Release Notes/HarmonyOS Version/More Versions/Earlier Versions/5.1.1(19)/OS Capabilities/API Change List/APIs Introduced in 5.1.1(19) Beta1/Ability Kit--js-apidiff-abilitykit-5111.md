---
title: "Ability Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-abilitykit-5111
fileName: js-apidiff-abilitykit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:13"
---
# Ability Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: continueManager; API declaration: function on(type: 'prepareContinue', context: Context, callback: AsyncCallback<ContinueResultInfo>): void; Difference: 401 | Class Name: continueManager; API declaration: function on(type: 'prepareContinue', context: Context, callback: AsyncCallback<ContinueResultInfo>): void; Difference: NA | api/@ohos.app.ability.continueManager.d.ts |
| Error code deleted | Class Name: continueManager; API declaration: function off(type: 'prepareContinue', context: Context, callback?: AsyncCallback<ContinueResultInfo>): void; Difference: 401 | Class Name: continueManager; API declaration: function off(type: 'prepareContinue', context: Context, callback?: AsyncCallback<ContinueResultInfo>): void; Difference: NA | api/@ohos.app.ability.continueManager.d.ts |
| Error code deleted | Class Name: UIExtensionContentSession; API declaration: loadContentByName(name: string, storage?: LocalStorage): void; Difference: 401 | Class Name: UIExtensionContentSession; API declaration: loadContentByName(name: string, storage?: LocalStorage): void; Difference: NA | api/@ohos.app.ability.UIExtensionContentSession.d.ts |
| Error code deleted | Class Name: Context; API declaration: createAreaModeContext(areaMode: contextConstant.AreaMode): Context; Difference: 401 | Class Name: Context; API declaration: createAreaModeContext(areaMode: contextConstant.AreaMode): Context; Difference: NA | api/application/Context.d.ts |
| Error code deleted | Class Name: UIAbilityContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: 401 | Class Name: UIAbilityContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: NA | api/application/UIAbilityContext.d.ts |
| Error code deleted | Class Name: UIExtensionContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: 401 | Class Name: UIExtensionContext; API declaration: setColorMode(colorMode: ConfigurationConstant.ColorMode): void; Difference: NA | api/application/UIExtensionContext.d.ts |
| API added | NA | Class Name: application; API declaration: export function createPluginModuleContext(context: Context, pluginBundleName: string, pluginModuleName: string): Promise<Context>; Difference: export function createPluginModuleContext(context: Context, pluginBundleName: string, pluginModuleName: string): Promise<Context>; | api/@ohos.app.ability.application.d.ts |
| API added | NA | Class Name: Params; API declaration: APP_LAUNCH_TRUSTLIST = 'ohos.params.appLaunchTrustList' Difference: APP_LAUNCH_TRUSTLIST = 'ohos.params.appLaunchTrustList' | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: Params; API declaration: DESTINATION_PLUGIN_ABILITY = 'ohos.params.pluginAbility' Difference: DESTINATION_PLUGIN_ABILITY = 'ohos.params.pluginAbility' | api/@ohos.app.ability.wantConstant.d.ts |
| API added | NA | Class Name: ExtensionAbilityType; API declaration: CALLER_INFO_QUERY = 25 Difference: CALLER_INFO_QUERY = 25 | api/@ohos.bundle.bundleManager.d.ts |
