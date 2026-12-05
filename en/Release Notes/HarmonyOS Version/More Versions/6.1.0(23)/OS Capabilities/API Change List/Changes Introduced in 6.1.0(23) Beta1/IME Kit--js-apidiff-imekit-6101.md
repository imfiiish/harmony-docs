---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-6101
fileName: js-apidiff-imekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: inputMethodEngine; API declaration: interface InputMethodEngine Difference: NA | Class Name: inputMethodEngine; API declaration: interface InputMethodEngine Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: on(type: 'inputStart', callback: (kbController: KeyboardController, textInputClient: TextInputClient) => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: on(type: 'inputStart', callback: (kbController: KeyboardController, textInputClient: TextInputClient) => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: off(type: 'inputStart', callback?: (kbController: KeyboardController, textInputClient: TextInputClient) => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: off(type: 'inputStart', callback?: (kbController: KeyboardController, textInputClient: TextInputClient) => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: on(type: 'keyboardShow' \| 'keyboardHide', callback: () => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: on(type: 'keyboardShow' \| 'keyboardHide', callback: () => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: on(type: 'keyboardShow' \| 'keyboardHide', callback: () => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: on(type: 'keyboardShow' \| 'keyboardHide', callback: () => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: off(type: 'keyboardShow' \| 'keyboardHide', callback?: () => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: off(type: 'keyboardShow' \| 'keyboardHide', callback?: () => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API deprecated version changed | Class Name: InputMethodEngine; API declaration: off(type: 'keyboardShow' \| 'keyboardHide', callback?: () => void): void; Difference: NA | Class Name: InputMethodEngine; API declaration: off(type: 'keyboardShow' \| 'keyboardHide', callback?: () => void): void; Difference: 23 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: const ENTER_KEY_TYPE_NEWLINE: number; Difference: const ENTER_KEY_TYPE_NEWLINE: number; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: InputMethodController; API declaration: attachWithUIContext(uiContext: UIContext, textConfig: TextConfig, attachOptions?: AttachOptions): Promise<void>; Difference: attachWithUIContext(uiContext: UIContext, textConfig: TextConfig, attachOptions?: AttachOptions): Promise<void>; | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: InputWindowInfo; API declaration: displayId?: number; Difference: displayId?: number; | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: export interface AttachOptions Difference: export interface AttachOptions | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: AttachOptions; API declaration: showKeyboard?: boolean; Difference: showKeyboard?: boolean; | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: AttachOptions; API declaration: requestKeyboardReason?: RequestKeyboardReason; Difference: requestKeyboardReason?: RequestKeyboardReason; | api/@ohos.inputMethod.d.ts |
| API deleted | Class Name: inputMethodEngine; API declaration: const ENTER_KEY_TYPE_NEWLINE: 8; Difference: const ENTER_KEY_TYPE_NEWLINE: 8; | NA | api/@ohos.inputMethodEngine.d.ts |
