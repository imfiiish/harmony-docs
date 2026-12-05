---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corefilekit-6101
fileName: js-apidiff-corefilekit-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:12"
---
# Core File Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: global; API declaration: declare namespace fileAccess Difference: NA | Class Name: global; API declaration: declare namespace fileAccess Difference: 23 | api/@ohos.file.fileAccess.d.ts |
| API added | NA | Class Name: FileUri; API declaration: get name(): string; Difference: get name(): string; | api/@ohos.file.fileuri.d.ts |
| API added | NA | Class Name: TaskSignal; API declaration: onCancel(callback: Callback<string>): void; Difference: onCancel(callback: Callback<string>): void; | api/@ohos.file.fs.d.ts |
| API added | NA | Class Name: DocumentSaveOptions; API declaration: autoCreateEmptyFile?: boolean; Difference: autoCreateEmptyFile?: boolean; | api/@ohos.file.picker.d.ts |
| API deleted | Class Name: FileUri; API declaration: readonly name: string; Difference: readonly name: string; | NA | api/@ohos.file.fileuri.d.ts |
| Changed custom type to compatible | Class Name: fileShare; API declaration: export type PolicyErrorResult = { /** * Indicates the failed uri of the policy information. * * @type { string } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ uri: string; /** * Indicates the error code of the failure in the policy information. * * @type { PolicyErrorCode } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ code: PolicyErrorCode; /** * Indicates the reason of the failure in the policy information. * * @type { string } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ message: string; }; Difference: export type PolicyErrorResult = { /** * Indicates the failed uri of the policy information. * * @type { string } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ uri: string; /** * Indicates the error code of the failure in the policy information. * * @type { PolicyErrorCode } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ code: PolicyErrorCode; /** * Indicates the reason of the failure in the policy information. * * @type { string } * @syscap SystemCapability.FileManagement.AppFileService.FolderAuthorization * @since 11 */ message: string; }; | Class Name: fileShare; API declaration: export interface PolicyErrorResult Difference: export interface PolicyErrorResult | api/@ohos.fileshare.d.ts |
