---
title: "Media Library Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-medialibrarykit-6011
fileName: js-apidiff-medialibrarykit-6011
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.1(21) > OS Capabilities > API Change List > APIs Introduced in 6.0.1(21) Beta1"
updated: "2026-09-14 03:12:12"
---
# Media Library Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: global; API declaration: export declare class PreselectedInfo Difference: export declare class PreselectedInfo | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: PreselectedInfo; API declaration: uri: string; Difference: uri: string; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: PreselectedInfo; API declaration: preselectablePickerIndex?: number; Difference: preselectablePickerIndex?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare class BadgeConfig Difference: export declare class BadgeConfig | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: BadgeConfig; API declaration: badgeType?: BadgeType; Difference: badgeType?: BadgeType; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: BadgeConfig; API declaration: uris?: Array<string>; Difference: uris?: Array<string>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: DataType; API declaration: SET_SELECTED_INFO = 3 Difference: SET_SELECTED_INFO = 3 | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: DataType; API declaration: SET_BADGE_CONFIGS = 4 Difference: SET_BADGE_CONFIGS = 4 | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare enum BadgeType Difference: export declare enum BadgeType | api/@ohos.file.PhotoPickerComponent.d.ets |
| API added | NA | Class Name: BadgeType; API declaration: BADGE_UPLOADED = 0 Difference: BADGE_UPLOADED = 0 | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PickerOptions; API declaration: pickerIndex?: number; Difference: pickerIndex?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PickerOptions; API declaration: preselectedInfos?: Array<PreselectedInfo>; Difference: preselectedInfos?: Array<PreselectedInfo>; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: PickerOptions; API declaration: badgeConfig?: BadgeConfig; Difference: badgeConfig?: BadgeConfig; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseItemInfo; API declaration: photoSubType?: photoAccessHelper.PhotoSubtype; Difference: photoSubType?: photoAccessHelper.PhotoSubtype; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseItemInfo; API declaration: dynamicRangeType?: photoAccessHelper.DynamicRangeType; Difference: dynamicRangeType?: photoAccessHelper.DynamicRangeType; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: BaseItemInfo; API declaration: orientation?: number; Difference: orientation?: number; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: PickerController; API declaration: addData(dataType: DataType, data: Object): void; Difference: addData(dataType: DataType, data: Object): void; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: PickerController; API declaration: deleteData(dataType: DataType, data: Object): void; Difference: deleteData(dataType: DataType, data: Object): void; | api/@ohos.file.PhotoPickerComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export declare class PreselectedInfo Difference: NA | Class Name: global; API declaration: Difference: export declare class PreselectedInfo | api/@ohos.file.PhotoPickerComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export declare class BadgeConfig Difference: NA | Class Name: global; API declaration: Difference: export declare class BadgeConfig | api/@ohos.file.PhotoPickerComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export declare enum BadgeType Difference: NA | Class Name: global; API declaration: Difference: export declare enum BadgeType | api/@ohos.file.PhotoPickerComponent.d.ets |
