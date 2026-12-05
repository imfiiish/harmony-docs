---
title: "Form Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-formkit-510
fileName: js-apidiff-formkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:20"
---
# Form Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：export default class FormEditExtensionAbility 差异内容：export default class FormEditExtensionAbility | api/@ohos.app.form.FormEditExtensionAbility.d.ts |
| 新增API | NA | 类名：FormEditExtensionAbility； API声明：context: FormEditExtensionContext; 差异内容：context: FormEditExtensionContext; | api/@ohos.app.form.FormEditExtensionAbility.d.ts |
| 新增API | NA | 类名：global； API声明：export default class FormEditExtensionContext 差异内容：export default class FormEditExtensionContext | api/application/FormEditExtensionContext.d.ts |
| 新增API | NA | 类名：FormEditExtensionContext； API声明：startSecondPage(want: Want): Promise<AbilityResult>; 差异内容：startSecondPage(want: Want): Promise<AbilityResult>; | api/application/FormEditExtensionContext.d.ts |
| 新增API | NA | 类名：FormDimension； API声明：DIMENSION_2_3 = 8 差异内容：DIMENSION_2_3 = 8 | api/@ohos.app.form.formInfo.d.ts |
| 新增API | NA | 类名：FormDimension； API声明：DIMENSION_3_3 = 9 差异内容：DIMENSION_3_3 = 9 | api/@ohos.app.form.formInfo.d.ts |
| 新增API | NA | 类名：formProvider； API声明：function openFormEditAbility(abilityName: string, formId: string, isMainPage?: boolean): void; 差异内容：function openFormEditAbility(abilityName: string, formId: string, isMainPage?: boolean): void; | api/@ohos.app.form.formProvider.d.ts |
| 新增API | NA | 类名：formProvider； API声明：function getPublishedFormInfoById(formId: string): Promise<formInfo.FormInfo>; 差异内容：function getPublishedFormInfoById(formId: string): Promise<formInfo.FormInfo>; | api/@ohos.app.form.formProvider.d.ts |
| 新增API | NA | 类名：formProvider； API声明：function getPublishedFormInfos(): Promise<Array<formInfo.FormInfo>>; 差异内容：function getPublishedFormInfos(): Promise<Array<formInfo.FormInfo>>; | api/@ohos.app.form.formProvider.d.ts |
| 新增API | NA | 类名：formProvider； API声明：function openFormManager(want: Want): void; 差异内容：function openFormManager(want: Want): void; | api/@ohos.app.form.formProvider.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@ohos.app.form.FormEditExtensionAbility.d.ts 差异内容：FormKit | api/@ohos.app.form.FormEditExtensionAbility.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api\application\FormEditExtensionContext.d.ts 差异内容：FormKit | api/application/FormEditExtensionContext.d.ts |
