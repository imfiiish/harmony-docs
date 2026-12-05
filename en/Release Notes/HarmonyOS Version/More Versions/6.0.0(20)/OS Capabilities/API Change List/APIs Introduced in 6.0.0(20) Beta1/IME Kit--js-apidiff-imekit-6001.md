---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-6001
fileName: js-apidiff-imekit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: TextInputType; API declaration: SCREEN_LOCK_PASSWORD Difference: SCREEN_LOCK_PASSWORD | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: TextInputType; API declaration: USER_NAME Difference: USER_NAME | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: TextInputType; API declaration: NEW_PASSWORD Difference: NEW_PASSWORD | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: TextInputType; API declaration: NUMBER_DECIMAL Difference: NUMBER_DECIMAL | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: TextInputType; API declaration: ONE_TIME_CODE Difference: ONE_TIME_CODE | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: export enum CapitalizeMode Difference: export enum CapitalizeMode | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: SENTENCES Difference: SENTENCES | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: WORDS Difference: WORDS | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: CHARACTERS Difference: CHARACTERS | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: const PATTERN_USER_NAME: number = 10; Difference: const PATTERN_USER_NAME: number = 10; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: const PATTERN_NEW_PASSWORD: number = 11; Difference: const PATTERN_NEW_PASSWORD: number = 11; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: const PATTERN_NUMBER_DECIMAL: number = 12; Difference: const PATTERN_NUMBER_DECIMAL: number = 12; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: const PATTERN_ONE_TIME_CODE: number = 13; Difference: const PATTERN_ONE_TIME_CODE: number = 13; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: export enum GradientMode Difference: export enum GradientMode | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: GradientMode; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: GradientMode; API declaration: LINEAR_GRADIENT = 1 Difference: LINEAR_GRADIENT = 1 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: interface ImmersiveEffect Difference: interface ImmersiveEffect | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: ImmersiveEffect; API declaration: gradientHeight: number; Difference: gradientHeight: number; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: ImmersiveEffect; API declaration: gradientMode: GradientMode; Difference: gradientMode: GradientMode; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: export enum CapitalizeMode Difference: export enum CapitalizeMode | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: SENTENCES Difference: SENTENCES | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: WORDS Difference: WORDS | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: CapitalizeMode; API declaration: CHARACTERS Difference: CHARACTERS | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodController; API declaration: discardTypingText(): Promise<void>; Difference: discardTypingText(): Promise<void>; | api/@ohos.inputMethod.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodAbility; API declaration: on(type: 'discardTypingText', callback: Callback<void>): void; Difference: on(type: 'discardTypingText', callback: Callback<void>): void; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodAbility; API declaration: off(type: 'discardTypingText', callback?: Callback<void>): void; Difference: off(type: 'discardTypingText', callback?: Callback<void>): void; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Panel; API declaration: setImmersiveEffect(effect: ImmersiveEffect): void; Difference: setImmersiveEffect(effect: ImmersiveEffect): void; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodProperty; API declaration: readonly enabledState?: EnabledState; Difference: readonly enabledState?: EnabledState; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InputAttribute; API declaration: placeholder?: string; Difference: placeholder?: string; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: InputAttribute; API declaration: abilityName?: string; Difference: abilityName?: string; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: TextConfig; API declaration: newEditBox?: boolean; Difference: newEditBox?: boolean; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: TextConfig; API declaration: capitalizeMode?: CapitalizeMode; Difference: capitalizeMode?: CapitalizeMode; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly placeholder?: string; Difference: readonly placeholder?: string; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly abilityName?: string; Difference: readonly abilityName?: string; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly capitalizeMode?: CapitalizeMode; Difference: readonly capitalizeMode?: CapitalizeMode; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly gradientMode?: GradientMode; Difference: readonly gradientMode?: GradientMode; | api/@ohos.inputMethodEngine.d.ts |
