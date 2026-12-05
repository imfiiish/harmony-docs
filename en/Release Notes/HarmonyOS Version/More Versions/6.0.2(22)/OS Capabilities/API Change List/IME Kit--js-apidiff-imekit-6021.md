---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-6021
fileName: js-apidiff-imekit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export type CustomValueType = number \| string \| boolean; Difference: export type CustomValueType = number \| string \| boolean; | api/@ohos.inputMethod.ExtraConfig.d.ts |
| API added | NA | Class Name: global; API declaration: export interface InputMethodExtraConfig Difference: export interface InputMethodExtraConfig | api/@ohos.inputMethod.ExtraConfig.d.ts |
| API added | NA | Class Name: InputMethodExtraConfig; API declaration: customSettings: Record<string, CustomValueType>; Difference: customSettings: Record<string, CustomValueType>; | api/@ohos.inputMethod.ExtraConfig.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: function onAttachmentDidFail(callback: Callback<AttachFailureReason>): void; Difference: function onAttachmentDidFail(callback: Callback<AttachFailureReason>): void; | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: function offAttachmentDidFail(callback?: Callback<AttachFailureReason>): void; Difference: function offAttachmentDidFail(callback?: Callback<AttachFailureReason>): void; | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: export enum AttachFailureReason Difference: export enum AttachFailureReason | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: AttachFailureReason; API declaration: CALLER_NOT_FOCUSED = 0 Difference: CALLER_NOT_FOCUSED = 0 | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: AttachFailureReason; API declaration: IME_ABNORMAL Difference: IME_ABNORMAL | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: AttachFailureReason; API declaration: SERVICE_ABNORMAL Difference: SERVICE_ABNORMAL | api/@ohos.inputMethod.d.ts |
| API added | NA | Class Name: Panel; API declaration: setSystemPanelButtonColor(fillColor: string \| undefined, backgroundColor: string \| undefined): Promise<void>; Difference: setSystemPanelButtonColor(fillColor: string \| undefined, backgroundColor: string \| undefined): Promise<void>; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: EditorAttribute; API declaration: readonly extraConfig?: InputMethodExtraConfig; Difference: readonly extraConfig?: InputMethodExtraConfig; | api/@ohos.inputMethodEngine.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.inputMethod.ExtraConfig.d.ts Difference: IMEKit | api/@ohos.inputMethod.ExtraConfig.d.ts |
