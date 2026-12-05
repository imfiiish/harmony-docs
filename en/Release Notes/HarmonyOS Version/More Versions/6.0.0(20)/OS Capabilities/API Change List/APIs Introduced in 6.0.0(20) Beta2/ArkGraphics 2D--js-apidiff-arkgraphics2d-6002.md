---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-6002
fileName: js-apidiff-arkgraphics2d-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: common2D; API declaration: interface Color4f Difference: interface Color4f | api/@ohos.graphics.common2D.d.ts |
| API added | NA | Class Name: Color4f; API declaration: alpha: number; Difference: alpha: number; | api/@ohos.graphics.common2D.d.ts |
| API added | NA | Class Name: Color4f; API declaration: red: number; Difference: red: number; | api/@ohos.graphics.common2D.d.ts |
| API added | NA | Class Name: Color4f; API declaration: green: number; Difference: green: number; | api/@ohos.graphics.common2D.d.ts |
| API added | NA | Class Name: Color4f; API declaration: blue: number; Difference: blue: number; | api/@ohos.graphics.common2D.d.ts |
| API added | NA | Class Name: text; API declaration: enum TextVerticalAlign Difference: enum TextVerticalAlign | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextVerticalAlign; API declaration: BASELINE = 0 Difference: BASELINE = 0 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextVerticalAlign; API declaration: BOTTOM = 1 Difference: BOTTOM = 1 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextVerticalAlign; API declaration: CENTER = 2 Difference: CENTER = 2 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextVerticalAlign; API declaration: TOP = 3 Difference: TOP = 3 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: PlaceholderAlignment; API declaration: FOLLOW_PARAGRAPH Difference: FOLLOW_PARAGRAPH | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: enum TextUndefinedGlyphDisplay Difference: enum TextUndefinedGlyphDisplay | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextUndefinedGlyphDisplay; API declaration: USE_DEFAULT Difference: USE_DEFAULT | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: TextUndefinedGlyphDisplay; API declaration: USE_TOFU Difference: USE_TOFU | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: function setTextUndefinedGlyphDisplay(noGlyphShow: TextUndefinedGlyphDisplay): void; Difference: function setTextUndefinedGlyphDisplay(noGlyphShow: TextUndefinedGlyphDisplay): void; | api/@ohos.graphics.text.d.ts |
| API deleted | Class Name: uiEffect; API declaration: interface Color Difference: interface Color | NA | api/@ohos.graphics.uiEffect.d.ts |
| API deleted | Class Name: Color; API declaration: red: number; Difference: red: number; | NA | api/@ohos.graphics.uiEffect.d.ts |
| API deleted | Class Name: Color; API declaration: green: number; Difference: green: number; | NA | api/@ohos.graphics.uiEffect.d.ts |
| API deleted | Class Name: Color; API declaration: blue: number; Difference: blue: number; | NA | api/@ohos.graphics.uiEffect.d.ts |
| API deleted | Class Name: Color; API declaration: alpha: number; Difference: alpha: number; | NA | api/@ohos.graphics.uiEffect.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Path; API declaration: approximate(acceptableError: number): Array<number>; Difference: approximate(acceptableError: number): Array<number>; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Path; API declaration: interpolate(other: Path, weight: number, interpolatedPath: Path): boolean; Difference: interpolate(other: Path, weight: number, interpolatedPath: Path): boolean; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Path; API declaration: isInterpolate(other: Path): boolean; Difference: isInterpolate(other: Path): boolean; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Pen; API declaration: setColor4f(color4f: common2D.Color4f, colorSpace: colorSpaceManager.ColorSpaceManager \| null): void; Difference: setColor4f(color4f: common2D.Color4f, colorSpace: colorSpaceManager.ColorSpaceManager \| null): void; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Pen; API declaration: getColor4f(): common2D.Color4f; Difference: getColor4f(): common2D.Color4f; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Brush; API declaration: setColor4f(color4f: common2D.Color4f, colorSpace: colorSpaceManager.ColorSpaceManager \| null): void; Difference: setColor4f(color4f: common2D.Color4f, colorSpace: colorSpaceManager.ColorSpaceManager \| null): void; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Brush; API declaration: getColor4f(): common2D.Color4f; Difference: getColor4f(): common2D.Color4f; | api/@ohos.graphics.drawing.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FontCollection; API declaration: unloadFontSync(name: string): void; Difference: unloadFontSync(name: string): void; | api/@ohos.graphics.text.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: FontCollection; API declaration: unloadFont(name: string): Promise<void>; Difference: unloadFont(name: string): Promise<void>; | api/@ohos.graphics.text.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Run; API declaration: getTextDirection(): TextDirection; Difference: getTextDirection(): TextDirection; | api/@ohos.graphics.text.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: Run; API declaration: getAdvances(range: Range): Array<common2D.Point>; Difference: getAdvances(range: Range): Array<common2D.Point>; | api/@ohos.graphics.text.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: ParagraphStyle; API declaration: verticalAlign?: TextVerticalAlign; Difference: verticalAlign?: TextVerticalAlign; | api/@ohos.graphics.text.d.ts |
