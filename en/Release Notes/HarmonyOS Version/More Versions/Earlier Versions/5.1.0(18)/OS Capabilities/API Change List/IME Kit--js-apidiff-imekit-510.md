---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-510
fileName: js-apidiff-imekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: InputMethodSetting; API declaration: showOptionalInputMethods(callback: AsyncCallback<boolean>): void; Difference: NA | Class Name: InputMethodSetting; API declaration: showOptionalInputMethods(callback: AsyncCallback<boolean>): void; Difference: 18 | api/@ohos.inputMethod.d.ts |
| API deprecated version changed | Class Name: InputMethodSetting; API declaration: showOptionalInputMethods(): Promise<boolean>; Difference: NA | Class Name: InputMethodSetting; API declaration: showOptionalInputMethods(): Promise<boolean>; Difference: 18 | api/@ohos.inputMethod.d.ts |
| Error code added | Class Name: Panel; API declaration: startMoving(): void; Difference: NA | Class Name: Panel; API declaration: startMoving(): void; Difference: 801 | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodAbility; API declaration: on(type: 'callingDisplayDidChange', callback: Callback<number>): void; Difference: on(type: 'callingDisplayDidChange', callback: Callback<number>): void; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputMethodAbility; API declaration: off(type: 'callingDisplayDidChange', callback?: Callback<number>): void; Difference: off(type: 'callingDisplayDidChange', callback?: Callback<number>): void; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly windowId?: number; Difference: readonly windowId?: number; | api/@ohos.inputMethodEngine.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EditorAttribute; API declaration: readonly displayId?: number; Difference: readonly displayId?: number; | api/@ohos.inputMethodEngine.d.ts |
