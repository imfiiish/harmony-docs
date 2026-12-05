---
title: "UI Design Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-uidesignkit-6003
fileName: js-apidiff-uidesignkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# UI Design Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Custom type changed | Class Name: global; API declaration: export declare type IconType = ResourceStr \| SymbolGlyphModifier; Difference: ResourceStr \| SymbolGlyphModifier | Class Name: global; API declaration: export declare type IconType = ResourceStr \| SymbolGlyphModifier \| PixelMap; Difference: ResourceStr \| SymbolGlyphModifier \| PixelMap | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare enum BlurStrategy Difference: export declare enum BlurStrategy | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: BlurStrategy; API declaration: ENABLE = 0 Difference: ENABLE = 0 | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: BlurStrategy; API declaration: DISABLE = 1 Difference: DISABLE = 1 | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: BlurStrategy; API declaration: ADAPTIVE = 2 Difference: ADAPTIVE = 2 | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPMenuParams Difference: export declare interface MultiWindowEntryInAPPMenuParams | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPMenuParams; API declaration: want: Want; Difference: want: Want; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface SuffixArrowIconOptions Difference: export declare interface SuffixArrowIconOptions | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconOptions; API declaration: arrowColor?: ResourceColor; Difference: arrowColor?: ResourceColor; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconOptions; API declaration: onClick?: OnClickCallback; Difference: onClick?: OnClickCallback; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconOptions; API declaration: arrowId?: string; Difference: arrowId?: string; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconOptions; API declaration: enable?: boolean; Difference: enable?: boolean; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconOptions; API declaration: accessibilityOptions?: AccessibilityOptions; Difference: accessibilityOptions?: AccessibilityOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface SuffixArrowIconTextOptions Difference: export declare interface SuffixArrowIconTextOptions | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconTextOptions; API declaration: startArrow?: SuffixArrowIconOptions; Difference: startArrow?: SuffixArrowIconOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconTextOptions; API declaration: text?: TextOptions; Difference: text?: TextOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconTextOptions; API declaration: endArrow?: SuffixArrowIconOptions; Difference: endArrow?: SuffixArrowIconOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare class SuffixArrowIconText Difference: export declare class SuffixArrowIconText | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: SuffixArrowIconText; API declaration: options?: SuffixArrowIconTextOptions; Difference: options?: SuffixArrowIconTextOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPIconOptions Difference: export declare interface MultiWindowEntryInAPPIconOptions | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPIconOptions; API declaration: iconColor?: ResourceColor; Difference: iconColor?: ResourceColor; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPIconOptions; API declaration: iconWeight?: number \| FontWeight \| string; Difference: iconWeight?: number \| FontWeight \| string; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPIconOptions; API declaration: iconSize?: number \| string \| Resource; Difference: iconSize?: number \| string \| Resource; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPIconOptions; API declaration: backgroundColor?: ResourceColor; Difference: backgroundColor?: ResourceColor; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPSubtitleOptions Difference: export declare interface MultiWindowEntryInAPPSubtitleOptions | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPSubtitleOptions; API declaration: modifier?: TextModifier; Difference: modifier?: TextModifier; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPStyle Difference: export declare interface MultiWindowEntryInAPPStyle | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPStyle; API declaration: iconOptions?: MultiWindowEntryInAPPIconOptions; Difference: iconOptions?: MultiWindowEntryInAPPIconOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPStyle; API declaration: subtitleOptions?: MultiWindowEntryInAPPSubtitleOptions; Difference: subtitleOptions?: MultiWindowEntryInAPPSubtitleOptions; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare class MultiWindowEntryInAPPAttribute Difference: export declare class MultiWindowEntryInAPPAttribute | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPParams Difference: export declare interface MultiWindowEntryInAPPParams | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPParams; API declaration: want: Want; Difference: want: Want; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPParams; API declaration: isShowSubtitle?: boolean; Difference: isShowSubtitle?: boolean; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: MultiWindowEntryInAPPParams; API declaration: multiWindowEntryInAPPStyle?: MultiWindowEntryInAPPStyle; Difference: multiWindowEntryInAPPStyle?: MultiWindowEntryInAPPStyle; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare type MultiWindowEntryInAPPInterface = (params: MultiWindowEntryInAPPParams) => MultiWindowEntryInAPPAttribute; Difference: export declare type MultiWindowEntryInAPPInterface = (params: MultiWindowEntryInAPPParams) => MultiWindowEntryInAPPAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: export declare const MultiWindowEntryInAPP: MultiWindowEntryInAPPInterface; Difference: export declare const MultiWindowEntryInAPP: MultiWindowEntryInAPPInterface; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: global; API declaration: declare const MultiWindowEntryInAPPInstance: MultiWindowEntryInAPPAttribute; Difference: declare const MultiWindowEntryInAPPInstance: MultiWindowEntryInAPPAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| API added | NA | Class Name: HdsActionBar; API declaration: @Param blurStrategy?: BlurStrategy; Difference: @Param blurStrategy?: BlurStrategy; | api/@hms.hds.HdsActionBar.d.ets |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: ActionBarButton; API declaration: @Trace buttonModifier?: ButtonModifier; Difference: @Trace buttonModifier?: ButtonModifier; | api/@hms.hds.HdsActionBar.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: HdsTabsAttribute; API declaration: blurStrategy(value: BlurStrategy): HdsTabsAttribute; Difference: blurStrategy(value: BlurStrategy): HdsTabsAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: HdsSideMenuMainItem; API declaration: updateBadge(badge?: HdsSideMenuBadgeParam): HdsSideMenuMainItem; Difference: updateBadge(badge?: HdsSideMenuBadgeParam): HdsSideMenuMainItem; | api/@hms.hds.HdsSideMenu.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: TitleBarStyleOptions; API declaration: blurStrategy?: BlurStrategy; Difference: blurStrategy?: BlurStrategy; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HdsNavigationMenuContentOptions; API declaration: multiWindowEntryInAPPMenu?: MultiWindowEntryInAPPMenuParams; Difference: multiWindowEntryInAPPMenu?: MultiWindowEntryInAPPMenuParams; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HdsNavigationTitleBarOptions; API declaration: enableComponentSafeArea?: boolean; Difference: enableComponentSafeArea?: boolean; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DynamicHideParams; API declaration: hideRatio?: number; Difference: hideRatio?: number; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SelectStyle; API declaration: showDefaultSelectedIcon?: boolean; Difference: showDefaultSelectedIcon?: boolean; | api/@hms.hds.hdsBaseComponent.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ActionBarButtonOptions; API declaration: buttonModifier?: ButtonModifier; Difference: buttonModifier?: ButtonModifier; | api/@hms.hds.HdsActionBar.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: HdsSideMenuMainItemParam; API declaration: badge?: HdsSideMenuBadgeParam; Difference: badge?: HdsSideMenuBadgeParam; | api/@hms.hds.HdsSideMenu.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: SnackBarStyleOptions; API declaration: blurStrategy?: BlurStrategy; Difference: blurStrategy?: BlurStrategy; | api/@hms.hds.HdsSnackBar.d.ets |
| Export symbol added | Class Name: global; API declaration: export declare interface MultiWindowEntryInAPPStyle Difference: NA | Class Name: global; API declaration: Difference: export declare interface MultiWindowEntryInAPPStyle | api/@hms.hds.hdsBaseComponent.d.ets |
| Export symbol added | Class Name: global; API declaration: export declare type MultiWindowEntryInAPPInterface = (params: MultiWindowEntryInAPPParams) => MultiWindowEntryInAPPAttribute; Difference: NA | Class Name: global; API declaration: Difference: export declare type MultiWindowEntryInAPPInterface = (params: MultiWindowEntryInAPPParams) => MultiWindowEntryInAPPAttribute; | api/@hms.hds.hdsBaseComponent.d.ets |
