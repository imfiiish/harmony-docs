---
title: "ArkUI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkui-7003
fileName: js-apidiff-arkui-7003
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Release"
updated: "2026-09-14 03:12:04"
---
# ArkUI

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name：display； API declaration：function setVirtualScreenSurface(screenId: number, surfaceId: string): Promise<void>; Difference：801 | Class Name：display； API declaration：function setVirtualScreenSurface(screenId: number, surfaceId: string): Promise<void>; Difference：NA | api/@ohos.display.d.ts |
| Property changed | Class Name：SwipeRefresherV2； API declaration：@Param content?: string; Difference：string | Class Name：SwipeRefresherV2； API declaration：@Param content?: ResourceStr; Difference：ResourceStr | api/@ohos.arkui.advanced.SwipeRefresherV2.d.ets |
| API added | NA | Class Name：global； API declaration：export declare type OnOverlayBackPressCallback = () => boolean; Difference：export declare type OnOverlayBackPressCallback = () => boolean; | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name：OverlayManagerOptions； API declaration：onBackPress?: OnOverlayBackPressCallback; Difference：onBackPress?: OnOverlayBackPressCallback; | api/@ohos.arkui.UIContext.d.ts |
| API added | NA | Class Name：Window； API declaration：isInWindowPostureMode(mode: WindowPostureMode): boolean; Difference：isInWindowPostureMode(mode: WindowPostureMode): boolean; | api/@ohos.window.d.ts |
| API added | NA | Class Name：Window； API declaration：onWindowPostureModeChange(mode: WindowPostureMode, callback: Callback<boolean>): void; Difference：onWindowPostureModeChange(mode: WindowPostureMode, callback: Callback<boolean>): void; | api/@ohos.window.d.ts |
| API added | NA | Class Name：Window； API declaration：offWindowPostureModeChange(mode: WindowPostureMode, callback?: Callback<boolean>): void; Difference：offWindowPostureModeChange(mode: WindowPostureMode, callback?: Callback<boolean>): void; | api/@ohos.window.d.ts |
| API added | NA | Class Name：window； API declaration：enum WindowPostureMode Difference：enum WindowPostureMode | api/@ohos.window.d.ts |
| API added | NA | Class Name：WindowPostureMode； API declaration：DESKTOP_MODE = 0 Difference：DESKTOP_MODE = 0 | api/@ohos.window.d.ts |
| API added | NA | Class Name：global； API declaration：declare enum TextEncoding Difference：declare enum TextEncoding | component/text_common.d.ts |
| API added | NA | Class Name：TextEncoding； API declaration：TEXT_ENCODING_UTF8 = 0 Difference：TEXT_ENCODING_UTF8 = 0 | component/text_common.d.ts |
| API added | NA | Class Name：TextEncoding； API declaration：TEXT_ENCODING_UTF16 = 1 Difference：TEXT_ENCODING_UTF16 = 1 | component/text_common.d.ts |
| API added | NA | Class Name：global； API declaration：export interface SelectionContainerOptions Difference：export interface SelectionContainerOptions | api/@ohos.arkui.components.SelectionContainer.d.ts |
| API added | NA | Class Name：SelectionContainerOptions； API declaration：controller: SelectionContainerController; Difference：controller: SelectionContainerController; | api/@ohos.arkui.components.SelectionContainer.d.ts |
| API added | NA | Class Name：global； API declaration：export declare class SelectionContainerController Difference：export declare class SelectionContainerController | api/@ohos.arkui.components.SelectionContainer.d.ts |
| API added | NA | Class Name：SelectionContainerController； API declaration：closeSelectionMenu(): void; Difference：closeSelectionMenu(): void; | api/@ohos.arkui.components.SelectionContainer.d.ts |
| API added | NA | Class Name：SelectionContainerController； API declaration：clearTextSelection(): void; Difference：clearTextSelection(): void; | api/@ohos.arkui.components.SelectionContainer.d.ts |
| API added | NA | Class Name：uiMaterial； API declaration：enum MaterialLevel Difference：enum MaterialLevel | api/@ohos.arkui.uiMaterial.d.ts |
| API added | NA | Class Name：MaterialLevel； API declaration：EXQUISITE = 0 Difference：EXQUISITE = 0 | api/@ohos.arkui.uiMaterial.d.ts |
| API added | NA | Class Name：MaterialLevel； API declaration：GENTLE = 1 Difference：GENTLE = 1 | api/@ohos.arkui.uiMaterial.d.ts |
| API added | NA | Class Name：MaterialLevel； API declaration：SMOOTH = 2 Difference：SMOOTH = 2 | api/@ohos.arkui.uiMaterial.d.ts |
| API added | NA | Class Name：uiMaterial； API declaration：function getGlobalMaterialLevel(): MaterialLevel; Difference：function getGlobalMaterialLevel(): MaterialLevel; | api/@ohos.arkui.uiMaterial.d.ts |
| API added | NA | Class Name：uiMaterial； API declaration：function isImmersiveMaterialSupported(): boolean; Difference：function isImmersiveMaterialSupported(): boolean; | api/@ohos.arkui.uiMaterial.d.ts |
| Initial version changed | Class Name：EllipseOptions； API declaration：width?: Length; Difference：18 | Class Name：EllipseOptions； API declaration：width?: Length; Difference：7 | component/ellipse.d.ts |
| Initial version changed | Class Name：EllipseOptions； API declaration：height?: Length; Difference：18 | Class Name：EllipseOptions； API declaration：height?: Length; Difference：7 | component/ellipse.d.ts |
| Initial version changed | Class Name：LineOptions； API declaration：width?: Length; Difference：18 | Class Name：LineOptions； API declaration：width?: Length; Difference：7 | component/line.d.ts |
| Initial version changed | Class Name：LineOptions； API declaration：height?: Length; Difference：18 | Class Name：LineOptions； API declaration：height?: Length; Difference：7 | component/line.d.ts |
| Initial version changed | Class Name：PathOptions； API declaration：width?: Length; Difference：18 | Class Name：PathOptions； API declaration：width?: Length; Difference：7 | component/path.d.ts |
| Initial version changed | Class Name：PathOptions； API declaration：height?: Length; Difference：18 | Class Name：PathOptions； API declaration：height?: Length; Difference：7 | component/path.d.ts |
| Initial version changed | Class Name：PathOptions； API declaration：commands?: ResourceStr; Difference：18 | Class Name：PathOptions； API declaration：commands?: ResourceStr; Difference：7 | component/path.d.ts |
| Initial version changed | Class Name：PolygonOptions； API declaration：width?: Length; Difference：18 | Class Name：PolygonOptions； API declaration：width?: Length; Difference：7 | component/polygon.d.ts |
| Initial version changed | Class Name：PolygonOptions； API declaration：height?: Length; Difference：18 | Class Name：PolygonOptions； API declaration：height?: Length; Difference：7 | component/polygon.d.ts |
| Initial version changed | Class Name：PolylineOptions； API declaration：width?: Length; Difference：18 | Class Name：PolylineOptions； API declaration：width?: Length; Difference：7 | component/polyline.d.ts |
| Initial version changed | Class Name：PolylineOptions； API declaration：height?: Length; Difference：18 | Class Name：PolylineOptions； API declaration：height?: Length; Difference：7 | component/polyline.d.ts |
| Initial version changed | Class Name：RectOptions； API declaration：width?: Length; Difference：18 | Class Name：RectOptions； API declaration：width?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RectOptions； API declaration：height?: Length; Difference：18 | Class Name：RectOptions； API declaration：height?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RectOptions； API declaration：radius?: Length \| Array<any>; Difference：18 | Class Name：RectOptions； API declaration：radius?: Length \| Array<any>; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RoundedRectOptions； API declaration：width?: Length; Difference：18 | Class Name：RoundedRectOptions； API declaration：width?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RoundedRectOptions； API declaration：height?: Length; Difference：18 | Class Name：RoundedRectOptions； API declaration：height?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RoundedRectOptions； API declaration：radiusWidth?: Length; Difference：18 | Class Name：RoundedRectOptions； API declaration：radiusWidth?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：RoundedRectOptions； API declaration：radiusHeight?: Length; Difference：18 | Class Name：RoundedRectOptions； API declaration：radiusHeight?: Length; Difference：7 | component/rect.d.ts |
| Initial version changed | Class Name：ViewportRect； API declaration：x?: Length; Difference：18 | Class Name：ViewportRect； API declaration：x?: Length; Difference：7 | component/shape.d.ts |
| Initial version changed | Class Name：ViewportRect； API declaration：y?: Length; Difference：18 | Class Name：ViewportRect； API declaration：y?: Length; Difference：7 | component/shape.d.ts |
| Initial version changed | Class Name：ViewportRect； API declaration：width?: Length; Difference：18 | Class Name：ViewportRect； API declaration：width?: Length; Difference：7 | component/shape.d.ts |
| Initial version changed | Class Name：ViewportRect； API declaration：height?: Length; Difference：18 | Class Name：ViewportRect； API declaration：height?: Length; Difference：7 | component/shape.d.ts |
| Addedkit | Class Name：global； API declaration：api\arkui\RenderNode.d.ts Difference：NA | Class Name：global； API declaration：api\arkui\RenderNode.d.ts Difference：ArkUI | api/arkui/RenderNode.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：LayoutManager； API declaration：getCharacterPositionAtCoordinate(x: number, y: number): PositionWithAffinity \| undefined; Difference：getCharacterPositionAtCoordinate(x: number, y: number): PositionWithAffinity \| undefined; | Class Name：LayoutManager； API declaration：getCharacterPositionAtCoordinate(x: number, y: number, encoding?: TextEncoding): PositionWithAffinity \| undefined; Difference：getCharacterPositionAtCoordinate(x: number, y: number, encoding?: TextEncoding): PositionWithAffinity \| undefined; | component/text_common.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：LayoutManager； API declaration：getGlyphRangeForCharacterRange(charRange: TextRange): Array<TextRange> \| undefined; Difference：getGlyphRangeForCharacterRange(charRange: TextRange): Array<TextRange> \| undefined; | Class Name：LayoutManager； API declaration：getGlyphRangeForCharacterRange(charRange: TextRange, encoding?: TextEncoding): Array<TextRange> \| undefined; Difference：getGlyphRangeForCharacterRange(charRange: TextRange, encoding?: TextEncoding): Array<TextRange> \| undefined; | component/text_common.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to an API | Class Name：LayoutManager； API declaration：getCharacterRangeForGlyphRange(glyphRange: TextRange): Array<TextRange> \| undefined; Difference：getCharacterRangeForGlyphRange(glyphRange: TextRange): Array<TextRange> \| undefined; | Class Name：LayoutManager； API declaration：getCharacterRangeForGlyphRange(glyphRange: TextRange, encoding?: TextEncoding): Array<TextRange> \| undefined; Difference：getCharacterRangeForGlyphRange(glyphRange: TextRange, encoding?: TextEncoding): Array<TextRange> \| undefined; | component/text_common.d.ts |
