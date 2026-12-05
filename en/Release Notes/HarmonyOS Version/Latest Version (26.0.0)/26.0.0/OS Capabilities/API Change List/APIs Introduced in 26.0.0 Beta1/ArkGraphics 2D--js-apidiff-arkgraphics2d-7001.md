---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-7001
fileName: js-apidiff-arkgraphics2d-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：ColorSpaceManager； API declaration：getColorSpaceName(): ColorSpace; Difference：NA | Class Name：ColorSpaceManager； API declaration：getColorSpaceName(): ColorSpace; Difference：18600001 | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code added | Class Name：ColorSpaceManager； API declaration：getWhitePoint(): Array<number>; Difference：NA | Class Name：ColorSpaceManager； API declaration：getWhitePoint(): Array<number>; Difference：18600001 | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code added | Class Name：ColorSpaceManager； API declaration：getGamma(): number; Difference：NA | Class Name：ColorSpaceManager； API declaration：getGamma(): number; Difference：18600001 | api/@ohos.graphics.colorSpaceManager.d.ts |
| Error code added | Class Name：ColorSpaceManager； API declaration：getColorSpaceName(): colorSpaceManager.ColorSpace; Difference：NA | Class Name：ColorSpaceManager； API declaration：getColorSpaceName(): colorSpaceManager.ColorSpace; Difference：18600001 | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| Error code added | Class Name：ColorSpaceManager； API declaration：getWhitePoint(): collections.Array<number>; Difference：NA | Class Name：ColorSpaceManager； API declaration：getWhitePoint(): collections.Array<number>; Difference：18600001 | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| Error code added | Class Name：ColorSpaceManager； API declaration：getGamma(): number; Difference：NA | Class Name：ColorSpaceManager； API declaration：getGamma(): number; Difference：18600001 | api/@ohos.graphics.sendableColorSpaceManager.d.ets |
| API added | NA | Class Name：Path； API declaration：convertToSvgString(): string; Difference：convertToSvgString(): string; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Path； API declaration：getPointData(): Array<common2D.Point>; Difference：getPointData(): Array<common2D.Point>; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Path； API declaration：getVerbData(): Array<PathIteratorVerb>; Difference：getVerbData(): Array<PathIteratorVerb>; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Path； API declaration：getConicWeightData(): Array<number>; Difference：getConicWeightData(): Array<number>; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Path； API declaration：getLastPoint(): common2D.Point; Difference：getLastPoint(): common2D.Point; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Path； API declaration：isEqual(path: Path): boolean; Difference：isEqual(path: Path): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Canvas； API declaration：drawGlyphs(glyphIds: Array<number>, glyphIdOffset: number, positions: Array<common2D.Point>, positionOffset: number, glyphCount: number, font: Font): void; Difference：drawGlyphs(glyphIds: Array<number>, glyphIdOffset: number, positions: Array<common2D.Point>, positionOffset: number, glyphCount: number, font: Font): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Canvas； API declaration：isOpaque(): boolean; Difference：isOpaque(): boolean; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：Canvas； API declaration：resetClip(): void; Difference：resetClip(): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：drawing； API declaration：class PointUtils Difference：class PointUtils | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：PointUtils； API declaration：static negate(point: common2D.Point): void; Difference：static negate(point: common2D.Point): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：PointUtils； API declaration：static offset(point: common2D.Point, dx: number, dy: number): void; Difference：static offset(point: common2D.Point, dx: number, dy: number): void; | api/@ohos.graphics.drawing.d.ts |
| API added | NA | Class Name：FontCollection； API declaration：setParagraphCachesEnabled(enable: boolean): void; Difference：setParagraphCachesEnabled(enable: boolean): void; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：ParagraphStyle； API declaration：firstLineHeadIndent?: number; Difference：firstLineHeadIndent?: number; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：ParagraphStyle； API declaration：tailIndents?: Array<number>; Difference：tailIndents?: Array<number>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：ParagraphStyle； API declaration：headIndents?: Array<number>; Difference：headIndents?: Array<number>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：ParagraphStyle； API declaration：orphanCharOptimization?: boolean; Difference：orphanCharOptimization?: boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Paragraph； API declaration：getProcessState(): TextProcessState; Difference：getProcessState(): TextProcessState; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Paragraph； API declaration：getTextDisplayState(): TextDisplayState; Difference：getTextDisplayState(): TextDisplayState; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Paragraph； API declaration：getParagraphStyle(): ParagraphStyle; Difference：getParagraphStyle(): ParagraphStyle; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Paragraph； API declaration：getVisibleTextRanges(): Array<Range>; Difference：getVisibleTextRanges(): Array<Range>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：text； API declaration：enum TextProcessState Difference：enum TextProcessState | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：INIT = 0 Difference：INIT = 0 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：INDEXED = 1 Difference：INDEXED = 1 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：SHAPED = 2 Difference：SHAPED = 2 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：LINE_BROKEN = 3 Difference：LINE_BROKEN = 3 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：FORMATTED = 4 Difference：FORMATTED = 4 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：PAINT = 5 Difference：PAINT = 5 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextProcessState； API declaration：UPDATE_ATTRIBUTE = 6 Difference：UPDATE_ATTRIBUTE = 6 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：text； API declaration：enum TextDisplayState Difference：enum TextDisplayState | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextDisplayState； API declaration：UNKNOWN = 0 Difference：UNKNOWN = 0 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextDisplayState； API declaration：ALL = 1 Difference：ALL = 1 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextDisplayState； API declaration：CLIP = 2 Difference：CLIP = 2 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextDisplayState； API declaration：OMITTED = 3 Difference：OMITTED = 3 | api/@ohos.graphics.text.d.ts |
