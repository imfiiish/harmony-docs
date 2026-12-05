---
title: "Graphics Accelerate Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-graphicsacceleratekit-5111
fileName: js-apidiff-graphicsacceleratekit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Graphics Accelerate Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: assetDownloadManager; API declaration: export enum AppDownloadStatus Difference: export enum AppDownloadStatus | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadStatus; API declaration: IN_PROGRESS = 0 Difference: IN_PROGRESS = 0 | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadStatus; API declaration: FINISH = 1 Difference: FINISH = 1 | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: assetDownloadManager; API declaration: export interface AppDownloadProgress Difference: export interface AppDownloadProgress | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: totalBytesWritten: number; Difference: totalBytesWritten: number; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: totalExpectedBytes: number; Difference: totalExpectedBytes: number; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: totalFiles: number; Difference: totalFiles: number; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: successCount: number; Difference: successCount: number; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: failureCount: number; Difference: failureCount: number; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: AppDownloadProgress; API declaration: status: AppDownloadStatus; Difference: status: AppDownloadStatus; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| API added | NA | Class Name: assetDownloadManager; API declaration: function reportDownloadProgress(progressInfo: AppDownloadProgress): void; Difference: function reportDownloadProgress(progressInfo: AppDownloadProgress): void; | api/@hms.gameAcceleration.assetDownloadManager.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: AssetAccelerationExtensionAbility; API declaration: onDownloadWithAppControl(requestType: ContentRequestType, manifestUrl: string, assetAccelerationExtensionInfo: AssetAccelerationExtensionInfo): Promise<boolean>; Difference: onDownloadWithAppControl(requestType: ContentRequestType, manifestUrl: string, assetAccelerationExtensionInfo: AssetAccelerationExtensionInfo): Promise<boolean>; | api/@hms.gameAcceleration.AssetAccelerationExtensionAbility.d.ts |
