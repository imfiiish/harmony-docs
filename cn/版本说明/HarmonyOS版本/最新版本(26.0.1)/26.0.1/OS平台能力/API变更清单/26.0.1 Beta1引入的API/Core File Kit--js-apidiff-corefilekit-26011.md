---
title: "Core File Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-corefilekit-26011
fileName: js-apidiff-corefilekit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# Core File Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：declare namespace volumeManager 差异内容：declare namespace volumeManager | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：volumeManager； API声明：export interface ExternalDiskInfo 差异内容：export interface ExternalDiskInfo | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalDiskInfo； API声明：diskId: string; 差异内容：diskId: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalDiskInfo； API声明：diskType: number; 差异内容：diskType: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalDiskInfo； API声明：volumeIds: Array<string>; 差异内容：volumeIds: Array<string>; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalDiskInfo； API声明：vendorId: number; 差异内容：vendorId: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalDiskInfo； API声明：productId: number; 差异内容：productId: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：volumeManager； API声明：export interface ExternalVolumeInfo 差异内容：export interface ExternalVolumeInfo | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：volumeId: string; 差异内容：volumeId: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：uuid: string; 差异内容：uuid: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：diskId: string; 差异内容：diskId: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：description: string; 差异内容：description: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：state: number; 差异内容：state: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：totalSize: number; 差异内容：totalSize: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：freeSize: number; 差异内容：freeSize: number; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：path: string; 差异内容：path: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：ExternalVolumeInfo； API声明：fsType: string; 差异内容：fsType: string; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：volumeManager； API声明：function getExternalDiskInfos(): Promise<Array<ExternalDiskInfo>>; 差异内容：function getExternalDiskInfos(): Promise<Array<ExternalDiskInfo>>; | api/@ohos.file.volumeManager.d.ts |
| 新增API | NA | 类名：volumeManager； API声明：function getExternalVolumeInfos(): Promise<Array<ExternalVolumeInfo>>; 差异内容：function getExternalVolumeInfos(): Promise<Array<ExternalVolumeInfo>>; | api/@ohos.file.volumeManager.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@ohos.file.volumeManager.d.ts 差异内容：CoreFileKit | api/@ohos.file.volumeManager.d.ts |
