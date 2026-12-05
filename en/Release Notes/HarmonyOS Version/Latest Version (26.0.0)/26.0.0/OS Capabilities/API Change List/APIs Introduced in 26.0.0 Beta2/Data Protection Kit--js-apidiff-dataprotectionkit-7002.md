---
title: "Data Protection Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-dataprotectionkit-7002
fileName: js-apidiff-dataprotectionkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# Data Protection Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Permission changed | Class Name：DlpConnPlugin； API declaration：connectServer(requestId: string, requestData: string, callback: Callback<string>): void; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | Class Name：DlpConnPlugin； API declaration：connectServer(requestId: string, requestData: string, callback: Callback<string>): void; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE [since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| Permission changed | Class Name：DlpConnManager； API declaration：static registerPlugin(plugin: DlpConnPlugin): number; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | Class Name：DlpConnManager； API declaration：static registerPlugin(plugin: DlpConnPlugin): number; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE [since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| Permission changed | Class Name：DlpConnManager； API declaration：static unregisterPlugin(): void; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | Class Name：DlpConnManager； API declaration：static unregisterPlugin(): void; Difference：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE [since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name：dlpPermission； API declaration：function setControlledAppLists(appLists: Array<string>, userId?: number): Promise<void>; Difference：function setControlledAppLists(appLists: Array<string>, userId?: number): Promise<void>; | api/@ohos.dlpPermission.d.ts |
| API added | NA | Class Name：dlpPermission； API declaration：function getControlledAppLists(): Promise<Array<string>>; Difference：function getControlledAppLists(): Promise<Array<string>>; | api/@ohos.dlpPermission.d.ts |
