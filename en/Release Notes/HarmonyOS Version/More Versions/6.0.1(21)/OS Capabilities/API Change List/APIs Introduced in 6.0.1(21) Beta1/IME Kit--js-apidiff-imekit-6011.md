---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-6011
fileName: js-apidiff-imekit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: inputMethodEngine; API declaration: interface SystemPanelInsets Difference: interface SystemPanelInsets | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: SystemPanelInsets; API declaration: readonly left: number; Difference: readonly left: number; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: SystemPanelInsets; API declaration: readonly right: number; Difference: readonly right: number; | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: SystemPanelInsets; API declaration: readonly bottom: number; Difference: readonly bottom: number; | api/@ohos.inputMethodEngine.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Panel; API declaration: getSystemPanelCurrentInsets(displayId: number): Promise<SystemPanelInsets>; Difference: getSystemPanelCurrentInsets(displayId: number): Promise<SystemPanelInsets>; | api/@ohos.inputMethodEngine.d.ts |
