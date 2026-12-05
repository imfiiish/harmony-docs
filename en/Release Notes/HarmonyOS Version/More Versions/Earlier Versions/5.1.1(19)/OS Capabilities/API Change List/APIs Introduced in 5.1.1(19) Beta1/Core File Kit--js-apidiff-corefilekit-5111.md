---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corefilekit-5111
fileName: js-apidiff-corefilekit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Core File Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: fileShare; API declaration: function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; Difference: 201 | Class Name: fileShare; API declaration: function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; Difference: NA | api/@ohos.fileshare.d.ts |
| Permission changed | Class Name: fileShare; API declaration: function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; Difference: ohos.permission.FILE_ACCESS_PERSIST | Class Name: fileShare; API declaration: function checkPersistentPermission(policies: Array<PolicyInfo>): Promise<Array<boolean>>; Difference: NA | api/@ohos.fileshare.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: DocumentSelectOptions; API declaration: isEncryptionSupported?: boolean; Difference: isEncryptionSupported?: boolean; | api/@ohos.file.picker.d.ts |
