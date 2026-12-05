---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-uidesignkit-7002
fileName: js-apidiff-uidesignkit-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:06"
---
# UI Design Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：global； API declaration：export declare type HdsColorSelectedCallback = (selectedColor: string) => void; Difference：export declare type HdsColorSelectedCallback = (selectedColor: string) => void; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：global； API declaration：export declare type HdsFavoritesUpdateCallback = (favoritesList: Array<string>) => void; Difference：export declare type HdsFavoritesUpdateCallback = (favoritesList: Array<string>) => void; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：global； API declaration：export declare struct HdsColorPicker Difference：export declare struct HdsColorPicker | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPicker； API declaration：@Param initialColor?: string; Difference：@Param initialColor?: string; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPicker； API declaration：@Event onColorSelected: HdsColorSelectedCallback; Difference：@Event onColorSelected: HdsColorSelectedCallback; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPicker； API declaration：@Param @Once initialFavoriteColors?: Array<string>; Difference：@Param @Once initialFavoriteColors?: Array<string>; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPicker； API declaration：@Event onFavoriteColorsUpdate?: HdsFavoritesUpdateCallback; Difference：@Event onFavoriteColorsUpdate?: HdsFavoritesUpdateCallback; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPicker； API declaration：@Param options?: HdsColorPickerOptions; Difference：@Param options?: HdsColorPickerOptions; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：global； API declaration：export declare enum HdsColorPickerTabType Difference：export declare enum HdsColorPickerTabType | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPickerTabType； API declaration：GRID = 0 Difference：GRID = 0 | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPickerTabType； API declaration：SPECTRUM = 1 Difference：SPECTRUM = 1 | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPickerTabType； API declaration：SLIDERS = 2 Difference：SLIDERS = 2 | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：global； API declaration：export interface HdsColorPickerOptions Difference：export interface HdsColorPickerOptions | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPickerOptions； API declaration：circleRadius?: number; Difference：circleRadius?: number; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsColorPickerOptions； API declaration：tabs?: HdsColorPickerTabType[]; Difference：tabs?: HdsColorPickerTabType[]; | api/@hms.hds.HdsColorPicker.d.ets |
| API added | NA | Class Name：HdsNavDestinationAttribute； API declaration：onResult(callback: Optional<Callback<ESObject>>): HdsNavDestinationAttribute; Difference：onResult(callback: Optional<Callback<ESObject>>): HdsNavDestinationAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：HdsNavDestinationAttribute； API declaration：onNewParam(callback: Optional<Callback<ESObject>>): HdsNavDestinationAttribute; Difference：onNewParam(callback: Optional<Callback<ESObject>>): HdsNavDestinationAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：CheckOptions； API declaration：radioStyle?: HdsRadioStyle; Difference：radioStyle?: HdsRadioStyle; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：global； API declaration：export declare interface HdsRadioStyle Difference：export declare interface HdsRadioStyle | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：HdsRadioStyle； API declaration：indicatorType?: HdsRadioIndicatorType; Difference：indicatorType?: HdsRadioIndicatorType; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：global； API declaration：export declare enum HdsRadioIndicatorType Difference：export declare enum HdsRadioIndicatorType | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：HdsRadioIndicatorType； API declaration：TICK = 0 Difference：TICK = 0 | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：HdsRadioIndicatorType； API declaration：CHECK_MARK = 100 Difference：CHECK_MARK = 100 | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name：SnackBarIconOptions； API declaration：iconBuilder?: CustomBuilder; Difference：iconBuilder?: CustomBuilder; | api/@hms.hds.HdsSnackBar.d.ets |
| API added | NA | Class Name：SnackBarIconOptions； API declaration：iconBuilderWidth?: LengthMetrics; Difference：iconBuilderWidth?: LengthMetrics; | api/@hms.hds.HdsSnackBar.d.ets |
| API added | NA | Class Name：SnackBarMessageOptions； API declaration：titleModifier?: TextModifier; Difference：titleModifier?: TextModifier; | api/@hms.hds.HdsSnackBar.d.ets |
| API added | NA | Class Name：SnackBarMessageOptions； API declaration：contentModifier?: TextModifier; Difference：contentModifier?: TextModifier; | api/@hms.hds.HdsSnackBar.d.ets |
| API added | NA | Class Name：SnackBarOperationOptions； API declaration：closeSymbolModifier?: SymbolGlyphModifier; Difference：closeSymbolModifier?: SymbolGlyphModifier; | api/@hms.hds.HdsSnackBar.d.ets |
| API added | NA | Class Name：global； API declaration：export interface HdsListItemStateStylesOptions Difference：export interface HdsListItemStateStylesOptions | api/@hms.hds.HdsStyle.d.ets |
| API added | NA | Class Name：HdsListItemStateStylesOptions； API declaration：selectedBackgroundColor?: ResourceColor; Difference：selectedBackgroundColor?: ResourceColor; | api/@hms.hds.HdsStyle.d.ets |
| API added | NA | Class Name：HdsListItemStateStylesOptions； API declaration：normalBackgroundColor?: ResourceColor; Difference：normalBackgroundColor?: ResourceColor; | api/@hms.hds.HdsStyle.d.ets |
| API added | NA | Class Name：HdsListItem； API declaration：@Prop listItemStateStyles?: HdsListItemStateStylesOptions; Difference：@Prop listItemStateStyles?: HdsListItemStateStylesOptions; | api/@hms.hds.HdsStyle.d.ets |
| Addedkit | Class Name：global； API declaration： Difference：NA | Class Name：global； API declaration：api@hms.hds.HdsColorPicker.d.ets Difference：UIDesignKit | api/@hms.hds.HdsColorPicker.d.ets |
