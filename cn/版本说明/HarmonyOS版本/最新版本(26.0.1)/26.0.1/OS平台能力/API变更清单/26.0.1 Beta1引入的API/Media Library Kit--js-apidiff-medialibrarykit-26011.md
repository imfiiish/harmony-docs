---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-medialibrarykit-26011
fileName: js-apidiff-medialibrarykit-26011
lang: cn
section: "版本说明 > HarmonyOS版本 > 最新版本(26.0.1) > 26.0.1 > OS平台能力 > API变更清单 > 26.0.1 Beta1引入的API"
updated: "2026-11-30 09:44:42"
---
# Media Library Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：PhotoPickerComponent； API声明：onUnselectableItemClicked?: UnselectableItemClickedCallback; 差异内容：onUnselectableItemClicked?: UnselectableItemClickedCallback; | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增API | NA | 类名：global； API声明：export declare class UnselectableItemInfo 差异内容：export declare class UnselectableItemInfo | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增API | NA | 类名：UnselectableItemInfo； API声明：public mimeType?: string; 差异内容：public mimeType?: string; | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增API | NA | 类名：UnselectableItemInfo； API声明：public photoSubType?: photoAccessHelper.PhotoSubtype; 差异内容：public photoSubType?: photoAccessHelper.PhotoSubtype; | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增API | NA | 类名：global； API声明：export type UnselectableItemClickedCallback = (unselectableItemInfo: UnselectableItemInfo) => void; 差异内容：export type UnselectableItemClickedCallback = (unselectableItemInfo: UnselectableItemInfo) => void; | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增API | NA | 类名：PhotoSelectOptions； API声明：pickerColorMode?: PickerColorMode; 差异内容：pickerColorMode?: PickerColorMode; | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：photoAccessHelper； API声明：export enum PickerColorMode 差异内容：export enum PickerColorMode | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：PickerColorMode； API声明：AUTO = 0 差异内容：AUTO = 0 | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：PickerColorMode； API声明：LIGHT = 1 差异内容：LIGHT = 1 | api/@ohos.file.photoAccessHelper.d.ts |
| 新增API | NA | 类名：PickerColorMode； API声明：DARK = 2 差异内容：DARK = 2 | api/@ohos.file.photoAccessHelper.d.ts |
| 新增导出符号 | 类名：global； API声明：export declare class UnselectableItemInfo 差异内容：NA | 类名：global； API声明： 差异内容：export declare class UnselectableItemInfo | api/@ohos.file.PhotoPickerComponent.d.ets |
| 新增导出符号 | 类名：global； API声明：export type UnselectableItemClickedCallback = (unselectableItemInfo: UnselectableItemInfo) => void; 差异内容：NA | 类名：global； API声明： 差异内容：export type UnselectableItemClickedCallback = (unselectableItemInfo: UnselectableItemInfo) => void; | api/@ohos.file.PhotoPickerComponent.d.ets |
