---
title: "Data Protection Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-dataprotectionkit-7001
fileName: js-apidiff-dataprotectionkit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# Data Protection Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 权限变更 | 类名：DlpConnPlugin； API声明：connectServer(requestId: string, requestData: string, callback: Callback<string>): void; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE | 类名：DlpConnPlugin； API声明：connectServer(requestId: string, requestData: string, callback: Callback<string>): void; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| 权限变更 | 类名：DlpConnManager； API声明：static registerPlugin(plugin: DlpConnPlugin): number; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE | 类名：DlpConnManager； API声明：static registerPlugin(plugin: DlpConnPlugin): number; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| 权限变更 | 类名：DlpConnManager； API声明：static unregisterPlugin(): void; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE | 类名：DlpConnManager； API声明：static unregisterPlugin(): void; 差异内容：ohos.permission.ENTERPRISE_ACCESS_DLP_FILE or ohos.permission.ACCESS_DLP_SERVICE[since 26.0.0] | api/@ohos.dlpPermission.d.ts |
| 新增API | NA | 类名：CustomProperty； API声明：options?: DlpFileQueryOptions; 差异内容：options?: DlpFileQueryOptions; | api/@ohos.dlpPermission.d.ts |
| 新增API | NA | 类名：dlpPermission； API声明：function queryOpenedEnterpriseDlpFiles(options?: DlpFileQueryOptions): Promise<Array<string>>; 差异内容：function queryOpenedEnterpriseDlpFiles(options?: DlpFileQueryOptions): Promise<Array<string>>; | api/@ohos.dlpPermission.d.ts |
| 新增API | NA | 类名：dlpPermission； API声明：function closeOpenedEnterpriseDlpFiles(options?: DlpFileQueryOptions): Promise<void>; 差异内容：function closeOpenedEnterpriseDlpFiles(options?: DlpFileQueryOptions): Promise<void>; | api/@ohos.dlpPermission.d.ts |
| 新增API | NA | 类名：dlpPermission； API声明：export interface DlpFileQueryOptions 差异内容：export interface DlpFileQueryOptions | api/@ohos.dlpPermission.d.ts |
| 新增API | NA | 类名：DlpFileQueryOptions； API声明：classificationLabel?: string; 差异内容：classificationLabel?: string; | api/@ohos.dlpPermission.d.ts |
