---
title: "Form Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-formkit-6003
fileName: js-apidiff-formkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Form Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: FormDimension; API declaration: Dimension_2_1 Difference: NA | Class Name: FormDimension; API declaration: Dimension_2_1 Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API deprecated version changed | Class Name: formProvider; API declaration: function getPublishedFormInfoById(formId: string): Promise<formInfo.FormInfo>; Difference: NA | Class Name: formProvider; API declaration: function getPublishedFormInfoById(formId: string): Promise<formInfo.FormInfo>; Difference: 20 | api/@ohos.app.form.formProvider.d.ts |
| API deprecated version changed | Class Name: formProvider; API declaration: function getPublishedFormInfos(): Promise<Array<formInfo.FormInfo>>; Difference: NA | Class Name: formProvider; API declaration: function getPublishedFormInfos(): Promise<Array<formInfo.FormInfo>>; Difference: 20 | api/@ohos.app.form.formProvider.d.ts |
| API added | NA | Class Name: FormParam; API declaration: ORIGINAL_FORM_KEY = 'ohos.extra.param.key.original_form_id' Difference: ORIGINAL_FORM_KEY = 'ohos.extra.param.key.original_form_id' | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: LaunchReason; API declaration: FORM_SIZE_CHANGE = 3 Difference: FORM_SIZE_CHANGE = 3 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formInfo; API declaration: interface RunningFormInfo Difference: interface RunningFormInfo | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly formId: string; Difference: readonly formId: string; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly bundleName: string; Difference: readonly bundleName: string; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly formLocation: FormLocation; Difference: readonly formLocation: FormLocation; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly moduleName: string; Difference: readonly moduleName: string; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly abilityName: string; Difference: readonly abilityName: string; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly formName: string; Difference: readonly formName: string; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: RunningFormInfo; API declaration: readonly dimension: number; Difference: readonly dimension: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formInfo; API declaration: enum FormLocation Difference: enum FormLocation | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: DESKTOP = 0 Difference: DESKTOP = 0 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: FORM_CENTER = 1 Difference: FORM_CENTER = 1 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: FORM_MANAGER = 2 Difference: FORM_MANAGER = 2 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: NEGATIVE_SCREEN = 3 Difference: NEGATIVE_SCREEN = 3 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: SCREEN_LOCK = 6 Difference: SCREEN_LOCK = 6 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormLocation; API declaration: AI_SUGGESTION = 7 Difference: AI_SUGGESTION = 7 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formProvider; API declaration: function getPublishedRunningFormInfoById(formId: string): Promise<formInfo.RunningFormInfo>; Difference: function getPublishedRunningFormInfoById(formId: string): Promise<formInfo.RunningFormInfo>; | api/@ohos.app.form.formProvider.d.ts |
| API added | NA | Class Name: formProvider; API declaration: function getPublishedRunningFormInfos(): Promise<Array<formInfo.RunningFormInfo>>; Difference: function getPublishedRunningFormInfos(): Promise<Array<formInfo.RunningFormInfo>>; | api/@ohos.app.form.formProvider.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: LiveFormExtensionContext; API declaration: startAbilityByLiveForm(want: Want): Promise<void>; Difference: startAbilityByLiveForm(want: Want): Promise<void>; | api/application/LiveFormExtensionContext.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FormExtensionAbility; API declaration: onFormLocationChanged(formId: string, newFormLocation: formInfo.FormLocation): void; Difference: onFormLocationChanged(formId: string, newFormLocation: formInfo.FormLocation): void; | api/@ohos.app.form.FormExtensionAbility.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FormExtensionAbility; API declaration: onSizeChanged(formId: string, newDimension: formInfo.FormDimension, newRect: formInfo.Rect): void; Difference: onSizeChanged(formId: string, newDimension: formInfo.FormDimension, newRect: formInfo.Rect): void; | api/@ohos.app.form.FormExtensionAbility.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class FormEditExtensionContext Difference: export default class FormEditExtensionContext | Class Name: global; API declaration: declare class FormEditExtensionContext Difference: NA | api/application/FormEditExtensionContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class FormExtensionContext Difference: export default class FormExtensionContext | Class Name: global; API declaration: declare class FormExtensionContext Difference: NA | api/application/FormExtensionContext.d.ts |
| Export symbol deleted | Class Name: global; API declaration: export default class LiveFormExtensionContext Difference: export default class LiveFormExtensionContext | Class Name: global; API declaration: declare class LiveFormExtensionContext Difference: NA | api/application/LiveFormExtensionContext.d.ts |
