---
title: "Scenario Fusion Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-scenariofusionkit-510
fileName: js-apidiff-scenariofusionkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Scenario Fusion Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export declare struct FunctionalInput Difference: export declare struct FunctionalInput | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInput; API declaration: @Prop params: functionalInputComponentManager.FunctionalInputParams; Difference: @Prop params: functionalInputComponentManager.FunctionalInputParams; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInput; API declaration: controller: functionalInputComponentManager.FunctionalInputController; Difference: controller: functionalInputComponentManager.FunctionalInputController; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInput; API declaration: build(): void; Difference: build(): void; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: global; API declaration: export declare namespace functionalInputComponentManager Difference: export declare namespace functionalInputComponentManager | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: functionalInputComponentManager; API declaration: export enum InputType Difference: export enum InputType | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: InputType; API declaration: SELECT_DISTRICT = 0 Difference: SELECT_DISTRICT = 0 | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: functionalInputComponentManager; API declaration: export interface FunctionalInputParams Difference: export interface FunctionalInputParams | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: inputType: InputType; Difference: inputType: InputType; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: textInputValue: TextInputOptions; Difference: textInputValue: TextInputOptions; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: inputAttributeModifier?: TextInputModifier; Difference: inputAttributeModifier?: TextInputModifier; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: icon?: Resource; Difference: icon?: Resource; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: iconImgModifier?: ImageModifier; Difference: iconImgModifier?: ImageModifier; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputParams; API declaration: iconSymbolModifier?: SymbolGlyphModifier; Difference: iconSymbolModifier?: SymbolGlyphModifier; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: functionalInputComponentManager; API declaration: export interface DistrictSelectResult Difference: export interface DistrictSelectResult | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: DistrictSelectResult; API declaration: inputContent: string; Difference: inputContent: string; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: DistrictSelectResult; API declaration: districtSelectResult: sceneMap.DistrictSelectResult; Difference: districtSelectResult: sceneMap.DistrictSelectResult; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: functionalInputComponentManager; API declaration: export class FunctionalInputController Difference: export class FunctionalInputController | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| API added | NA | Class Name: FunctionalInputController; API declaration: onSelectDistrict(callback: AsyncCallback<DistrictSelectResult>): FunctionalInputController; Difference: onSelectDistrict(callback: AsyncCallback<DistrictSelectResult>): FunctionalInputController; | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@hms.core.atomicserviceComponent.atomicserviceInput.d.ets Difference: ScenarioFusionKit | api/@hms.core.atomicserviceComponent.atomicserviceInput.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonParams; API declaration: buttonModifier?: ButtonModifier; Difference: buttonModifier?: ButtonModifier; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonParams; API declaration: textModifier?: TextModifier; Difference: textModifier?: TextModifier; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: FunctionalButtonParams; API declaration: loadingProgressModifier?: LoadingProgressModifier; Difference: loadingProgressModifier?: LoadingProgressModifier; | api/@hms.core.atomicserviceComponent.atomicserviceUi.d.ets |
