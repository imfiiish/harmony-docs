---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-6101
fileName: js-apidiff-arkgraphics2d-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getColorSpaceName(): ColorSpace; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getColorSpaceName(): ColorSpace; Difference: NA | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getWhitePoint(): Array<number>; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getWhitePoint(): Array<number>; Difference: NA | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getGamma(): number; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getGamma(): number; Difference: NA | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getColorSpaceName(): colorSpaceManager.ColorSpace; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getColorSpaceName(): colorSpaceManager.ColorSpace; Difference: NA | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getWhitePoint(): collections.Array<number>; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getWhitePoint(): collections.Array<number>; Difference: NA | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| Error code deleted | Class Name: ColorSpaceManager; API declaration: getGamma(): number; Difference: 18600001 | Class Name: ColorSpaceManager; API declaration: getGamma(): number; Difference: NA | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| Function changed | Class Name: Pen; API declaration: setShaderEffect(shaderEffect: ShaderEffect): void; Difference: shaderEffect: ShaderEffect | Class Name: Pen; API declaration: setShaderEffect(shaderEffect: ShaderEffect \| null): void; Difference: shaderEffect: ShaderEffect \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Pen; API declaration: setColorFilter(filter: ColorFilter): void; Difference: filter: ColorFilter | Class Name: Pen; API declaration: setColorFilter(filter: ColorFilter \| null): void; Difference: filter: ColorFilter \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Pen; API declaration: setMaskFilter(filter: MaskFilter): void; Difference: filter: MaskFilter | Class Name: Pen; API declaration: setMaskFilter(filter: MaskFilter \| null): void; Difference: filter: MaskFilter \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Pen; API declaration: setPathEffect(effect: PathEffect): void; Difference: effect: PathEffect | Class Name: Pen; API declaration: setPathEffect(effect: PathEffect \| null): void; Difference: effect: PathEffect \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Pen; API declaration: setShadowLayer(shadowLayer: ShadowLayer): void; Difference: shadowLayer: ShadowLayer | Class Name: Pen; API declaration: setShadowLayer(shadowLayer: ShadowLayer \| null): void; Difference: shadowLayer: ShadowLayer \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Brush; API declaration: setColorFilter(filter: ColorFilter): void; Difference: filter: ColorFilter | Class Name: Brush; API declaration: setColorFilter(filter: ColorFilter \| null): void; Difference: filter: ColorFilter \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Brush; API declaration: setMaskFilter(filter: MaskFilter): void; Difference: filter: MaskFilter | Class Name: Brush; API declaration: setMaskFilter(filter: MaskFilter \| null): void; Difference: filter: MaskFilter \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Brush; API declaration: setShadowLayer(shadowLayer: ShadowLayer): void; Difference: shadowLayer: ShadowLayer | Class Name: Brush; API declaration: setShadowLayer(shadowLayer: ShadowLayer \| null): void; Difference: shadowLayer: ShadowLayer \| null | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Brush; API declaration: setShaderEffect(shaderEffect: ShaderEffect): void; Difference: shaderEffect: ShaderEffect | Class Name: Brush; API declaration: setShaderEffect(shaderEffect: ShaderEffect \| null): void; Difference: shaderEffect: ShaderEffect \| null | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: drawing; API declaration: enum VertexMode Difference: enum VertexMode | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: VertexMode; API declaration: TRIANGLES_VERTEXMODE = 0 Difference: TRIANGLES_VERTEXMODE = 0 | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: VertexMode; API declaration: TRIANGLESSTRIP_VERTEXMODE = 1 Difference: TRIANGLESSTRIP_VERTEXMODE = 1 | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: VertexMode; API declaration: TRIANGLESFAN_VERTEXMODE = 2 Difference: TRIANGLESFAN_VERTEXMODE = 2 | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Path; API declaration: isInverseFillType(): boolean; Difference: isInverseFillType(): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Path; API declaration: toggleInverseFillType(): void; Difference: toggleInverseFillType(): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Canvas; API declaration: drawVertices(vertexMode: VertexMode, vertexCount: number, positions: Array<common2D.Point>, texs: Array<common2D.Point> \| null, colors: Array<number> \| null, indexCount: number, indices: Array<number> \| null, mode: BlendMode): void; Difference: drawVertices(vertexMode: VertexMode, vertexCount: number, positions: Array<common2D.Point>, texs: Array<common2D.Point> \| null, colors: Array<number> \| null, indexCount: number, indices: Array<number> \| null, mode: BlendMode): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Typeface; API declaration: isBold(): boolean; Difference: isBold(): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Typeface; API declaration: isItalic(): boolean; Difference: isItalic(): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Region; API declaration: isRect(): boolean; Difference: isRect(): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: Region; API declaration: quickContains(left: number, top: number, right: number, bottom: number): boolean; Difference: quickContains(left: number, top: number, right: number, bottom: number): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name: FontCollection; API declaration: loadFontSyncWithCheck(name: string, path: string \| Resource, index?: number): void; Difference: loadFontSyncWithCheck(name: string, path: string \| Resource, index?: number): void; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontCollection; API declaration: loadFontWithCheck(name: string, path: string \| Resource, index?: number): Promise<void>; Difference: loadFontWithCheck(name: string, path: string \| Resource, index?: number): Promise<void>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: ParagraphStyle; API declaration: compressHeadPunctuation?: boolean; Difference: compressHeadPunctuation?: boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: ParagraphStyle; API declaration: includeFontPadding?: boolean; Difference: includeFontPadding?: boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: ParagraphStyle; API declaration: fallbackLineSpacing?: boolean; Difference: fallbackLineSpacing?: boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: localPostscriptName?: string; Difference: localPostscriptName?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: localFullName?: string; Difference: localFullName?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: localFamilyName?: string; Difference: localFamilyName?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: localSubFamilyName?: string; Difference: localSubFamilyName?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: version?: string; Difference: version?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: manufacture?: string; Difference: manufacture?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: copyright?: string; Difference: copyright?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: trademark?: string; Difference: trademark?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: license?: string; Difference: license?: string; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: FontDescriptor; API declaration: index?: number; Difference: index?: number; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: function isFontSupported(fontURL: string \| Resource): boolean; Difference: function isFontSupported(fontURL: string \| Resource): boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: function getFontUnicodeSet(path: string \| Resource, index: number): Promise<Array<number>>; Difference: function getFontUnicodeSet(path: string \| Resource, index: number): Promise<Array<number>>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: function getFontCount(path: string \| Resource): number; Difference: function getFontCount(path: string \| Resource): number; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name: text; API declaration: function getFontPathsByType(fontType: SystemFontType): Array<string>; Difference: function getFontPathsByType(fontType: SystemFontType): Array<string>; | api/@ohos.graphics.text.d.ts |
