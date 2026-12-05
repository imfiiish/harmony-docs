---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-6004
fileName: js-apidiff-arkui-6004
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta5"
updated: "2026-09-14 03:12:09"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Widget permission changed | Class Name: global; API declaration: declare namespace curves Difference: NA | Class Name: global; API declaration: declare namespace curves Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: curves; API declaration: enum Curve Difference: NA | Class Name: curves; API declaration: export enum Curve Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Linear Difference: NA | Class Name: Curve; API declaration: Linear Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Ease Difference: NA | Class Name: Curve; API declaration: Ease Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: EaseIn Difference: NA | Class Name: Curve; API declaration: EaseIn Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: EaseOut Difference: NA | Class Name: Curve; API declaration: EaseOut Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: EaseInOut Difference: NA | Class Name: Curve; API declaration: EaseInOut Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: FastOutSlowIn Difference: NA | Class Name: Curve; API declaration: FastOutSlowIn Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: LinearOutSlowIn Difference: NA | Class Name: Curve; API declaration: LinearOutSlowIn Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: FastOutLinearIn Difference: NA | Class Name: Curve; API declaration: FastOutLinearIn Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: ExtremeDeceleration Difference: NA | Class Name: Curve; API declaration: ExtremeDeceleration Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Sharp Difference: NA | Class Name: Curve; API declaration: Sharp Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Rhythm Difference: NA | Class Name: Curve; API declaration: Rhythm Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Smooth Difference: NA | Class Name: Curve; API declaration: Smooth Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: Curve; API declaration: Friction Difference: NA | Class Name: Curve; API declaration: Friction Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: curves; API declaration: interface ICurve Difference: NA | Class Name: curves; API declaration: export interface ICurve Difference: form | api/@ohos.curves.d.ts |
| Widget permission changed | Class Name: ICurve; API declaration: interpolate(fraction: number): number; Difference: NA | Class Name: ICurve; API declaration: interpolate(fraction: number): number; Difference: form | api/@ohos.curves.d.ts |
| Error code deleted | Class Name: uiAppearance; API declaration: function getDarkMode(): DarkMode; Difference: 401 | Class Name: uiAppearance; API declaration: function getDarkMode(): DarkMode; Difference: NA | api/@ohos.uiAppearance.d.ts |
| Error code deleted | Class Name: uiAppearance; API declaration: function getFontScale(): number; Difference: 401 | Class Name: uiAppearance; API declaration: function getFontScale(): number; Difference: NA | api/@ohos.uiAppearance.d.ts |
| Error code deleted | Class Name: uiAppearance; API declaration: function getFontWeightScale(): number; Difference: 401 | Class Name: uiAppearance; API declaration: function getFontWeightScale(): number; Difference: NA | api/@ohos.uiAppearance.d.ts |
| Error code deleted | Class Name: LengthMetrics; API declaration: static resource(value: Resource): LengthMetrics; Difference: 180001,180002 | Class Name: LengthMetrics; API declaration: static resource(value: Resource): LengthMetrics; Difference: NA | api/arkui/Graphics.d.ts |
| Function changed | Class Name: SymbolGlyphAttribute; API declaration: shaderStyle(shaders: Array<ShaderStyle>): SymbolGlyphAttribute; Difference: shaders: Array<ShaderStyle> | Class Name: SymbolGlyphAttribute; API declaration: shaderStyle(shader: Array<ShaderStyle \| undefined> \| ShaderStyle): SymbolGlyphAttribute; Difference: shader: Array<ShaderStyle \| undefined> \| ShaderStyle | component/symbolglyph.d.ts |
| API added | NA | Class Name: global; API declaration: declare enum ReplaceEffectType Difference: declare enum ReplaceEffectType | component/symbolglyph.d.ts |
| API added | NA | Class Name: ReplaceEffectType; API declaration: SEQUENTIAL = 0 Difference: SEQUENTIAL = 0 | component/symbolglyph.d.ts |
| API added | NA | Class Name: ReplaceEffectType; API declaration: CROSS_FADE = 1 Difference: CROSS_FADE = 1 | component/symbolglyph.d.ts |
| API added | NA | Class Name: ReplaceEffectType; API declaration: SLASH_OVERLAY = 2 Difference: SLASH_OVERLAY = 2 | component/symbolglyph.d.ts |
| API added | NA | Class Name: StickyStyle; API declaration: BOTH = 3 Difference: BOTH = 3 | component/list.d.ts |
| API deleted | Class Name: global; API declaration: declare class DisableSymbolEffect Difference: declare class DisableSymbolEffect | NA | component/symbolglyph.d.ts |
| API deleted | Class Name: DisableSymbolEffect; API declaration: scope?: EffectScope; Difference: scope?: EffectScope; | NA | component/symbolglyph.d.ts |
| API deleted | Class Name: global; API declaration: declare class QuickReplaceSymbolEffect Difference: declare class QuickReplaceSymbolEffect | NA | component/symbolglyph.d.ts |
| API deleted | Class Name: QuickReplaceSymbolEffect; API declaration: scope?: EffectScope; Difference: scope?: EffectScope; | NA | component/symbolglyph.d.ts |
| API deleted | Class Name: global; API declaration: declare enum TextChangeReason Difference: declare enum TextChangeReason | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: UNKNOWN = 0 Difference: UNKNOWN = 0 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: INPUT = 1 Difference: INPUT = 1 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: PASTE = 2 Difference: PASTE = 2 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: CUT = 3 Difference: CUT = 3 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: DRAG = 4 Difference: DRAG = 4 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: AUTO_FILL = 5 Difference: AUTO_FILL = 5 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: AI_WRITE = 6 Difference: AI_WRITE = 6 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: REDO = 7 Difference: REDO = 7 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: UNDO = 8 Difference: UNDO = 8 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: CONTROLLER = 9 Difference: CONTROLLER = 9 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: ACCESSIBILITY = 10 Difference: ACCESSIBILITY = 10 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: COLLABORATION = 11 Difference: COLLABORATION = 11 | NA | component/text_common.d.ts |
| API deleted | Class Name: TextChangeReason; API declaration: STYLUS = 12 Difference: STYLUS = 12 | NA | component/text_common.d.ts |
| Function changed | Class Name: TextDataDetectorConfig; API declaration: onDetectResultUpdate?: (result: string) => void; Difference: (result: string) => void | Class Name: TextDataDetectorConfig; API declaration: onDetectResultUpdate?: Callback<string>; Difference: Callback<string> | component/text_common.d.ts |
| Class Added Optional Member | Class Name: global; API declaration: Difference: NA | Class Name: ReplaceSymbolEffect; API declaration: replaceType?: ReplaceEffectType; Difference: replaceType?: ReplaceEffectType; | component/symbolglyph.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Padding; API declaration: top?: Length; Difference: top?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Padding; API declaration: right?: Length; Difference: right?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Padding; API declaration: bottom?: Length; Difference: bottom?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Padding; API declaration: left?: Length; Difference: left?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeWidths; API declaration: top?: Length; Difference: top?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeWidths; API declaration: right?: Length; Difference: right?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeWidths; API declaration: bottom?: Length; Difference: bottom?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeWidths; API declaration: left?: Length; Difference: left?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineWidths; API declaration: top?: Dimension; Difference: top?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineWidths; API declaration: right?: Dimension; Difference: right?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineWidths; API declaration: bottom?: Dimension; Difference: bottom?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineWidths; API declaration: left?: Dimension; Difference: left?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BorderRadiuses; API declaration: topLeft?: Length; Difference: topLeft?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BorderRadiuses; API declaration: topRight?: Length; Difference: topRight?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BorderRadiuses; API declaration: bottomLeft?: Length; Difference: bottomLeft?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: BorderRadiuses; API declaration: bottomRight?: Length; Difference: bottomRight?: Length; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OutlineRadiuses; API declaration: topLeft?: Dimension; Difference: topLeft?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OutlineRadiuses; API declaration: topRight?: Dimension; Difference: topRight?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OutlineRadiuses; API declaration: bottomLeft?: Dimension; Difference: bottomLeft?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: OutlineRadiuses; API declaration: bottomRight?: Dimension; Difference: bottomRight?: Dimension; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeColors; API declaration: top?: ResourceColor; Difference: top?: ResourceColor; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeColors; API declaration: right?: ResourceColor; Difference: right?: ResourceColor; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeColors; API declaration: bottom?: ResourceColor; Difference: bottom?: ResourceColor; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeColors; API declaration: left?: ResourceColor; Difference: left?: ResourceColor; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeStyles; API declaration: top?: BorderStyle; Difference: top?: BorderStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeStyles; API declaration: right?: BorderStyle; Difference: right?: BorderStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeStyles; API declaration: bottom?: BorderStyle; Difference: bottom?: BorderStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeStyles; API declaration: left?: BorderStyle; Difference: left?: BorderStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineStyles; API declaration: top?: OutlineStyle; Difference: top?: OutlineStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineStyles; API declaration: right?: OutlineStyle; Difference: right?: OutlineStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineStyles; API declaration: bottom?: OutlineStyle; Difference: bottom?: OutlineStyle; | component/units.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: EdgeOutlineStyles; API declaration: left?: OutlineStyle; Difference: left?: OutlineStyle; | component/units.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Offset; API declaration: dx: Length; Difference: dx: Length; | component/units.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Offset; API declaration: dy: Length; Difference: dy: Length; | component/units.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LengthConstrain; API declaration: minLength: Length; Difference: minLength: Length; | component/units.d.ts |
| Mandatory property added to an API | Class Name: global; API declaration: Difference: NA | Class Name: LengthConstrain; API declaration: maxLength: Length; Difference: maxLength: Length; | component/units.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface ShapeSize Difference: NA | Class Name: global; API declaration: Difference: export interface ShapeSize | api/@ohos.arkui.shape.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface RectShapeOptions Difference: NA | Class Name: global; API declaration: Difference: export interface RectShapeOptions | api/@ohos.arkui.shape.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface RoundRectShapeOptions Difference: NA | Class Name: global; API declaration: Difference: export interface RoundRectShapeOptions | api/@ohos.arkui.shape.d.ts |
| Export symbol added | Class Name: global; API declaration: export interface PathShapeOptions Difference: NA | Class Name: global; API declaration: Difference: export interface PathShapeOptions | api/@ohos.arkui.shape.d.ts |
