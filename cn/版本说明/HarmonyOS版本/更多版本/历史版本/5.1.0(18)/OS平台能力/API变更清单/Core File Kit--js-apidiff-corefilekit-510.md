---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-corefilekit-510
fileName: js-apidiff-corefilekit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:19"
---
# Core File Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：PhotoViewMIMETypes； API声明：IMAGE_TYPE = 'image/*' 差异内容：NA | 类名：PhotoViewMIMETypes； API声明：IMAGE_TYPE = 'image/*' 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoViewMIMETypes； API声明：VIDEO_TYPE = 'video/*' 差异内容：NA | 类名：PhotoViewMIMETypes； API声明：VIDEO_TYPE = 'video/*' 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoViewMIMETypes； API声明：IMAGE_VIDEO_TYPE = '/' 差异内容：NA | 类名：PhotoViewMIMETypes； API声明：IMAGE_VIDEO_TYPE = '/' 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoSelectOptions； API声明：MIMEType?: PhotoViewMIMETypes; 差异内容：NA | 类名：PhotoSelectOptions； API声明：MIMEType?: PhotoViewMIMETypes; 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoSelectOptions； API声明：maxSelectNumber?: number; 差异内容：NA | 类名：PhotoSelectOptions； API声明：maxSelectNumber?: number; 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoSelectResult； API声明：photoUris: Array<string>; 差异内容：NA | 类名：PhotoSelectResult； API声明：photoUris: Array<string>; 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoSelectResult； API声明：isOriginalPhoto: boolean; 差异内容：NA | 类名：PhotoSelectResult； API声明：isOriginalPhoto: boolean; 差异内容：18 | api/@ohos.file.picker.d.ts |
| API废弃版本变更 | 类名：PhotoSaveOptions； API声明：newFileNames?: Array<string>; 差异内容：NA | 类名：PhotoSaveOptions； API声明：newFileNames?: Array<string>; 差异内容：18 | api/@ohos.file.picker.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getTotalSize(callback: AsyncCallback<number>): void; 差异内容：9 | 类名：storageStatistics； API声明：function getTotalSize(callback: AsyncCallback<number>): void; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getTotalSize(): Promise<number>; 差异内容：9 | 类名：storageStatistics； API声明：function getTotalSize(): Promise<number>; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getTotalSizeSync(): number; 差异内容：10 | 类名：storageStatistics； API声明：function getTotalSizeSync(): number; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getFreeSize(callback: AsyncCallback<number>): void; 差异内容：9 | 类名：storageStatistics； API声明：function getFreeSize(callback: AsyncCallback<number>): void; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getFreeSize(): Promise<number>; 差异内容：9 | 类名：storageStatistics； API声明：function getFreeSize(): Promise<number>; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
| 起始版本有变化 | 类名：storageStatistics； API声明：function getFreeSizeSync(): number; 差异内容：10 | 类名：storageStatistics； API声明：function getFreeSizeSync(): number; 差异内容：15 | api/@ohos.file.storageStatistics.d.ts |
