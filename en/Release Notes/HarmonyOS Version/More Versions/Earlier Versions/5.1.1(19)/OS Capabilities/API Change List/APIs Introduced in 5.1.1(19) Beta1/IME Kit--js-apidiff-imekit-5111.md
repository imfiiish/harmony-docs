---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-5111
fileName: js-apidiff-imekit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: inputMethodEngine; API declaration: export enum RequestKeyboardReason Difference: export enum RequestKeyboardReason | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: RequestKeyboardReason; API declaration: NONE = 0 Difference: NONE = 0 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: RequestKeyboardReason; API declaration: MOUSE = 1 Difference: MOUSE = 1 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: RequestKeyboardReason; API declaration: TOUCH = 2 Difference: TOUCH = 2 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: RequestKeyboardReason; API declaration: OTHER = 20 Difference: OTHER = 20 | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethodEngine; API declaration: export interface AttachOptions Difference: export interface AttachOptions | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: AttachOptions; API declaration: requestKeyboardReason?: RequestKeyboardReason; Difference: requestKeyboardReason?: RequestKeyboardReason; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputClient; API declaration: getAttachOptions(): AttachOptions; Difference: getAttachOptions(): AttachOptions; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputClient; API declaration: on(type: 'attachOptionsDidChange', callback: Callback<AttachOptions>): void; Difference: on(type: 'attachOptionsDidChange', callback: Callback<AttachOptions>): void; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: InputClient; API declaration: off(type: 'attachOptionsDidChange', callback?: Callback<AttachOptions>): void; Difference: off(type: 'attachOptionsDidChange', callback?: Callback<AttachOptions>): void; | api/@ohos.inputMethodEngine.d.ts |
