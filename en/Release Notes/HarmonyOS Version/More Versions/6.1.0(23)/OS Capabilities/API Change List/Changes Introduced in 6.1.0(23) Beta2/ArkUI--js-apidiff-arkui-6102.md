---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-6102
fileName: js-apidiff-arkui-6102
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta2"
updated: "2026-09-14 03:12:09"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: global; API declaration: declare class ActionSheet Difference: 26 | Class Name: global; API declaration: declare class ActionSheet Difference: NA | component/action_sheet.d.ts |
| API deprecated version changed | Class Name: global; API declaration: declare class AlertDialog Difference: 26 | Class Name: global; API declaration: declare class AlertDialog Difference: NA | component/alert_dialog.d.ts |
| Error code added | Class Name: componentSnapshot; API declaration: function getSync(id: string, options?: SnapshotOptions): image.PixelMap; Difference: NA | Class Name: componentSnapshot; API declaration: function getSync(id: string, options?: SnapshotOptions): image.PixelMap; Difference: 160003 | api/@ohos.arkui.componentSnapshot.d.ts |
| API added | NA | Class Name: UIContext; API declaration: setCustomKeyboardContinueFeature(feature: CustomKeyboardContinueFeature): void; Difference: setCustomKeyboardContinueFeature(feature: CustomKeyboardContinueFeature): void; | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: global; API declaration: export const enum CustomKeyboardContinueFeature Difference: export const enum CustomKeyboardContinueFeature | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: CustomKeyboardContinueFeature; API declaration: ENABLED = 0 Difference: ENABLED = 0 | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: CustomKeyboardContinueFeature; API declaration: DISABLED = 1 Difference: DISABLED = 1 | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface VerticalAlignParam Difference: declare interface VerticalAlignParam | component/common.d.ts |
| API added | NA | Class Name: VerticalAlignParam; API declaration: anchor: string; Difference: anchor: string; | component/common.d.ts |
| API added | NA | Class Name: VerticalAlignParam; API declaration: align: VerticalAlign; Difference: align: VerticalAlign; | component/common.d.ts |
| API added | NA | Class Name: global; API declaration: declare interface HorizontalAlignParam Difference: declare interface HorizontalAlignParam | component/common.d.ts |
| API added | NA | Class Name: HorizontalAlignParam; API declaration: anchor: string; Difference: anchor: string; | component/common.d.ts |
| API added | NA | Class Name: HorizontalAlignParam; API declaration: align: HorizontalAlign; Difference: align: HorizontalAlign; | component/common.d.ts |
| API added | NA | Class Name: MarqueeOptions; API declaration: spacing?: LengthMetrics; Difference: spacing?: LengthMetrics; | component/marquee.d.ts |
| API added | NA | Class Name: MarqueeOptions; API declaration: delay?: number; Difference: delay?: number; | component/marquee.d.ts |
| API added | NA | Class Name: SwiperController; API declaration: startFakeDrag(): boolean; Difference: startFakeDrag(): boolean; | component/swiper.d.ts |
| API added | NA | Class Name: SwiperController; API declaration: fakeDragBy(offset: number): boolean; Difference: fakeDragBy(offset: number): boolean; | component/swiper.d.ts |
| API added | NA | Class Name: SwiperController; API declaration: stopFakeDrag(): boolean; Difference: stopFakeDrag(): boolean; | component/swiper.d.ts |
| API added | NA | Class Name: SwiperController; API declaration: isFakeDragging(): boolean; Difference: isFakeDragging(): boolean; | component/swiper.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: left?: { anchor: string; align: HorizontalAlign; }; Difference: { anchor: string; align: HorizontalAlign; } | Class Name: AlignRuleOption; API declaration: left?: HorizontalAlignParam; Difference: HorizontalAlignParam | component/common.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: right?: { anchor: string; align: HorizontalAlign; }; Difference: { anchor: string; align: HorizontalAlign; } | Class Name: AlignRuleOption; API declaration: right?: HorizontalAlignParam; Difference: HorizontalAlignParam | component/common.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: middle?: { anchor: string; align: HorizontalAlign; }; Difference: { anchor: string; align: HorizontalAlign; } | Class Name: AlignRuleOption; API declaration: middle?: HorizontalAlignParam; Difference: HorizontalAlignParam | component/common.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: top?: { anchor: string; align: VerticalAlign; }; Difference: { anchor: string; align: VerticalAlign; } | Class Name: AlignRuleOption; API declaration: top?: VerticalAlignParam; Difference: VerticalAlignParam | component/common.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: bottom?: { anchor: string; align: VerticalAlign; }; Difference: { anchor: string; align: VerticalAlign; } | Class Name: AlignRuleOption; API declaration: bottom?: VerticalAlignParam; Difference: VerticalAlignParam | component/common.d.ts |
| Compatible refactoring of property types with anonymous objects | Class Name: AlignRuleOption; API declaration: center?: { anchor: string; align: VerticalAlign; }; Difference: { anchor: string; align: VerticalAlign; } | Class Name: AlignRuleOption; API declaration: center?: VerticalAlignParam; Difference: VerticalAlignParam | component/common.d.ts |
