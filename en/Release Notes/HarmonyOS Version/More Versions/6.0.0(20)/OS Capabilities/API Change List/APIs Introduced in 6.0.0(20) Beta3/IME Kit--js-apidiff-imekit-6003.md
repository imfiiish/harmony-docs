---
title: "IME Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-imekit-6003
fileName: js-apidiff-imekit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# IME Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: InputClient; API declaration: getAttachOptions(): AttachOptions; Difference: 801 | Class Name: InputClient; API declaration: getAttachOptions(): AttachOptions; Difference: NA | api/@ohos.inputMethodEngine.d.ts |
| Error code deleted | Class Name: InputClient; API declaration: on(type: 'attachOptionsDidChange', callback: Callback<AttachOptions>): void; Difference: 801 | Class Name: InputClient; API declaration: on(type: 'attachOptionsDidChange', callback: Callback<AttachOptions>): void; Difference: NA | api/@ohos.inputMethodEngine.d.ts |
| API added | NA | Class Name: inputMethod; API declaration: function setSimpleKeyboardEnabled(enable: boolean): void; Difference: function setSimpleKeyboardEnabled(enable: boolean): void; | api/@ohos.inputMethod.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: AttachOptions; API declaration: isSimpleKeyboardEnabled?: boolean; Difference: isSimpleKeyboardEnabled?: boolean; | api/@ohos.inputMethodEngine.d.ts |
