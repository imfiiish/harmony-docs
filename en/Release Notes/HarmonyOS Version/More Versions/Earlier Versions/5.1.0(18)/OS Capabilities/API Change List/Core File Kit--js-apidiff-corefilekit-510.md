---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-corefilekit-510
fileName: js-apidiff-corefilekit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:12"
---
# Core File Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: PhotoViewMIMETypes; API declaration: IMAGE_TYPE = 'image/*' Difference: NA | Class Name: PhotoViewMIMETypes; API declaration: IMAGE_TYPE = 'image/*' Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoViewMIMETypes; API declaration: VIDEO_TYPE = 'video/*' Difference: NA | Class Name: PhotoViewMIMETypes; API declaration: VIDEO_TYPE = 'video/*' Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoViewMIMETypes; API declaration: IMAGE_VIDEO_TYPE = '/' Difference: NA | Class Name: PhotoViewMIMETypes; API declaration: IMAGE_VIDEO_TYPE = '/' Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoSelectOptions; API declaration: MIMEType?: PhotoViewMIMETypes; Difference: NA | Class Name: PhotoSelectOptions; API declaration: MIMEType?: PhotoViewMIMETypes; Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoSelectOptions; API declaration: maxSelectNumber?: number; Difference: NA | Class Name: PhotoSelectOptions; API declaration: maxSelectNumber?: number; Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoSelectResult; API declaration: photoUris: Array<string>; Difference: NA | Class Name: PhotoSelectResult; API declaration: photoUris: Array<string>; Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoSelectResult; API declaration: isOriginalPhoto: boolean; Difference: NA | Class Name: PhotoSelectResult; API declaration: isOriginalPhoto: boolean; Difference: 18 | api/@ohos.file.picker.d.ts |
| API deprecated version changed | Class Name: PhotoSaveOptions; API declaration: newFileNames?: Array<string>; Difference: NA | Class Name: PhotoSaveOptions; API declaration: newFileNames?: Array<string>; Difference: 18 | api/@ohos.file.picker.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getTotalSize(callback: AsyncCallback<number>): void; Difference: 9 | Class Name: storageStatistics; API declaration: function getTotalSize(callback: AsyncCallback<number>): void; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getTotalSize(): Promise<number>; Difference: 9 | Class Name: storageStatistics; API declaration: function getTotalSize(): Promise<number>; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getTotalSizeSync(): number; Difference: 10 | Class Name: storageStatistics; API declaration: function getTotalSizeSync(): number; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getFreeSize(callback: AsyncCallback<number>): void; Difference: 9 | Class Name: storageStatistics; API declaration: function getFreeSize(callback: AsyncCallback<number>): void; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getFreeSize(): Promise<number>; Difference: 9 | Class Name: storageStatistics; API declaration: function getFreeSize(): Promise<number>; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
| Initial version changed | Class Name: storageStatistics; API declaration: function getFreeSizeSync(): number; Difference: 10 | Class Name: storageStatistics; API declaration: function getFreeSizeSync(): number; Difference: 15 | api/@ohos.file.storageStatistics.d.ts |
