---
title: "IME Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-imekit-5051
fileName: js-apidiff-imekit-5051
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.5(17) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:18"
---
# IME Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：inputMethod； API声明：export type SetPreviewTextCallback = (text: string, range: Range) => void; 差异内容：export type SetPreviewTextCallback = (text: string, range: Range) => void; | api/@ohos.inputMethod.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：InputMethodController； API声明：on(type: 'setPreviewText', callback: SetPreviewTextCallback): void; 差异内容：on(type: 'setPreviewText', callback: SetPreviewTextCallback): void; | api/@ohos.inputMethod.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：InputMethodController； API声明：off(type: 'setPreviewText', callback?: SetPreviewTextCallback): void; 差异内容：off(type: 'setPreviewText', callback?: SetPreviewTextCallback): void; | api/@ohos.inputMethod.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：InputMethodController； API声明：on(type: 'finishTextPreview', callback: Callback<void>): void; 差异内容：on(type: 'finishTextPreview', callback: Callback<void>): void; | api/@ohos.inputMethod.d.ts |
| 接口新增可选或必选方法 | 类名：global； API声明： 差异内容：NA | 类名：InputMethodController； API声明：off(type: 'finishTextPreview', callback?: Callback<void>): void; 差异内容：off(type: 'finishTextPreview', callback?: Callback<void>): void; | api/@ohos.inputMethod.d.ts |
