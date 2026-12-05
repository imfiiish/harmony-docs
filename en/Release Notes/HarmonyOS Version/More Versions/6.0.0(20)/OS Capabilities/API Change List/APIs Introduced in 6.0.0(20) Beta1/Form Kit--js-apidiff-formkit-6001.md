---
title: "Form Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-formkit-6001
fileName: js-apidiff-formkit-6001
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta1"
updated: "2026-09-14 03:12:12"
---
# Form Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: FormInfo; API declaration: colorMode: ColorMode; Difference: NA | Class Name: FormInfo; API declaration: colorMode: ColorMode; Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API deprecated version changed | Class Name: formInfo; API declaration: enum ColorMode Difference: NA | Class Name: formInfo; API declaration: enum ColorMode Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API deprecated version changed | Class Name: ColorMode; API declaration: MODE_AUTO = -1 Difference: NA | Class Name: ColorMode; API declaration: MODE_AUTO = -1 Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API deprecated version changed | Class Name: ColorMode; API declaration: MODE_DARK = 0 Difference: NA | Class Name: ColorMode; API declaration: MODE_DARK = 0 Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API deprecated version changed | Class Name: ColorMode; API declaration: MODE_LIGHT = 1 Difference: NA | Class Name: ColorMode; API declaration: MODE_LIGHT = 1 Difference: 20 | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: global; API declaration: export interface LiveFormInfo Difference: export interface LiveFormInfo | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormInfo; API declaration: formId: string; Difference: formId: string; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormInfo; API declaration: rect: formInfo.Rect; Difference: rect: formInfo.Rect; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormInfo; API declaration: borderRadius: number; Difference: borderRadius: number; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class LiveFormExtensionAbility Difference: export default class LiveFormExtensionAbility | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormExtensionAbility; API declaration: context: LiveFormExtensionContext; Difference: context: LiveFormExtensionContext; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormExtensionAbility; API declaration: onLiveFormCreate(liveFormInfo: LiveFormInfo, session: UIExtensionContentSession): void; Difference: onLiveFormCreate(liveFormInfo: LiveFormInfo, session: UIExtensionContentSession): void; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: LiveFormExtensionAbility; API declaration: onLiveFormDestroy(liveFormInfo: LiveFormInfo): void; Difference: onLiveFormDestroy(liveFormInfo: LiveFormInfo): void; | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| API added | NA | Class Name: global; API declaration: export default class LiveFormExtensionContext Difference: export default class LiveFormExtensionContext | api/application/LiveFormExtensionContext.d.ts |
| API added | NA | Class Name: LiveFormExtensionContext; API declaration: setBackgroundImage(res: Resource): Promise<void>; Difference: setBackgroundImage(res: Resource): Promise<void>; | api/application/LiveFormExtensionContext.d.ts |
| API added | NA | Class Name: FormParam; API declaration: FORM_WIDTH_VP_KEY = 'ohos.extra.param.key.form_width_vp' Difference: FORM_WIDTH_VP_KEY = 'ohos.extra.param.key.form_width_vp' | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: FormParam; API declaration: FORM_HEIGHT_VP_KEY = 'ohos.extra.param.key.form_height_vp' Difference: FORM_HEIGHT_VP_KEY = 'ohos.extra.param.key.form_height_vp' | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formInfo; API declaration: interface OverflowInfo Difference: interface OverflowInfo | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: OverflowInfo; API declaration: area: Rect; Difference: area: Rect; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: OverflowInfo; API declaration: duration: number; Difference: duration: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formInfo; API declaration: interface Rect Difference: interface Rect | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: Rect; API declaration: left: number; Difference: left: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: Rect; API declaration: top: number; Difference: top: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: Rect; API declaration: width: number; Difference: width: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: Rect; API declaration: height: number; Difference: height: number; | api/@ohos.app.form.formInfo.d.ts |
| API added | NA | Class Name: formProvider; API declaration: function requestOverflow(formId: string, overflowInfo: formInfo.OverflowInfo): Promise<void>; Difference: function requestOverflow(formId: string, overflowInfo: formInfo.OverflowInfo): Promise<void>; | api/@ohos.app.form.formProvider.d.ts |
| API added | NA | Class Name: formProvider; API declaration: function cancelOverflow(formId: string): Promise<void>; Difference: function cancelOverflow(formId: string): Promise<void>; | api/@ohos.app.form.formProvider.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api@ohos.app.form.LiveFormExtensionAbility.d.ts Difference: FormKit | api/@ohos.app.form.LiveFormExtensionAbility.d.ts |
| Addedkit | Class Name: global; API declaration: Difference: NA | Class Name: global; API declaration: api\application\LiveFormExtensionContext.d.ts Difference: FormKit | api/application/LiveFormExtensionContext.d.ts |
