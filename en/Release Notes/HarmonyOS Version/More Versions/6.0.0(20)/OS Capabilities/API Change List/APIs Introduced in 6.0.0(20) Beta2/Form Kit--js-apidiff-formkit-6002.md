---
title: "Form Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-formkit-6002
fileName: js-apidiff-formkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:12"
---
# Form Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: formProvider; API declaration: function getFormRect(formId: string): Promise<formInfo.Rect>; Difference: function getFormRect(formId: string): Promise<formInfo.Rect>; | api/@ohos.app.form.formProvider.d.ts |
| API deleted | Class Name: FormParam; API declaration: FORM_WIDTH_VP_KEY = 'ohos.extra.param.key.form_width_vp' Difference: FORM_WIDTH_VP_KEY = 'ohos.extra.param.key.form_width_vp' | NA | api/@ohos.app.form.formInfo.d.ts |
| API deleted | Class Name: FormParam; API declaration: FORM_HEIGHT_VP_KEY = 'ohos.extra.param.key.form_height_vp' Difference: FORM_HEIGHT_VP_KEY = 'ohos.extra.param.key.form_height_vp' | NA | api/@ohos.app.form.formInfo.d.ts |
| API deleted | Class Name: LiveFormExtensionContext; API declaration: setBackgroundImage(res: Resource): Promise<void>; Difference: setBackgroundImage(res: Resource): Promise<void>; | NA | api/application/LiveFormExtensionContext.d.ts |
| API updated to support for atomic services | Class Name: formInfo; API declaration: interface OverflowInfo Difference: NA | Class Name: formInfo; API declaration: interface OverflowInfo Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: OverflowInfo; API declaration: area: Rect; Difference: NA | Class Name: OverflowInfo; API declaration: area: Rect; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: OverflowInfo; API declaration: duration: number; Difference: NA | Class Name: OverflowInfo; API declaration: duration: number; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: formInfo; API declaration: interface Rect Difference: NA | Class Name: formInfo; API declaration: interface Rect Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: Rect; API declaration: left: number; Difference: NA | Class Name: Rect; API declaration: left: number; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: Rect; API declaration: top: number; Difference: NA | Class Name: Rect; API declaration: top: number; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: Rect; API declaration: width: number; Difference: NA | Class Name: Rect; API declaration: width: number; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: Rect; API declaration: height: number; Difference: NA | Class Name: Rect; API declaration: height: number; Difference: atomicservice | api/@ohos.app.form.formInfo.d.ts |
| API updated to support for atomic services | Class Name: formProvider; API declaration: function requestOverflow(formId: string, overflowInfo: formInfo.OverflowInfo): Promise<void>; Difference: NA | Class Name: formProvider; API declaration: function requestOverflow(formId: string, overflowInfo: formInfo.OverflowInfo): Promise<void>; Difference: atomicservice | api/@ohos.app.form.formProvider.d.ts |
| API updated to support for atomic services | Class Name: formProvider; API declaration: function cancelOverflow(formId: string): Promise<void>; Difference: NA | Class Name: formProvider; API declaration: function cancelOverflow(formId: string): Promise<void>; Difference: atomicservice | api/@ohos.app.form.formProvider.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OverflowInfo; API declaration: useDefaultAnimation?: boolean; Difference: useDefaultAnimation?: boolean; | api/@ohos.app.form.formInfo.d.ts |
