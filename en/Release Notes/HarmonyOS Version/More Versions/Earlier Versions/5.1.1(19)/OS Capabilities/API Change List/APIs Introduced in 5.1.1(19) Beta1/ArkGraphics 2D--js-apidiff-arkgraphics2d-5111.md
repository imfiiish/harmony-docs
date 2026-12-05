---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-5111
fileName: js-apidiff-arkgraphics2d-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: Path; API declaration: getSegment(forceClosed: boolean, start: number, stop: number, startWithMoveTo: boolean, dst: Path): boolean; Difference: 401 | Class Name: Path; API declaration: getSegment(forceClosed: boolean, start: number, stop: number, startWithMoveTo: boolean, dst: Path): boolean; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Canvas; API declaration: drawArcWithCenter(arc: common2D.Rect, startAngle: number, sweepAngle: number, useCenter: boolean): void; Difference: 401 | Class Name: Canvas; API declaration: drawArcWithCenter(arc: common2D.Rect, startAngle: number, sweepAngle: number, useCenter: boolean): void; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Canvas; API declaration: clear(color: common2D.Color \| number): void; Difference: 401 | Class Name: Canvas; API declaration: clear(color: common2D.Color \| number): void; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Canvas; API declaration: quickRejectPath(path: Path): boolean; Difference: 401 | Class Name: Canvas; API declaration: quickRejectPath(path: Path): boolean; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Canvas; API declaration: quickRejectRect(rect: common2D.Rect): boolean; Difference: 401 | Class Name: Canvas; API declaration: quickRejectRect(rect: common2D.Rect): boolean; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Typeface; API declaration: static makeFromRawFile(rawfile: Resource): Typeface; Difference: 401 | Class Name: Typeface; API declaration: static makeFromRawFile(rawfile: Resource): Typeface; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Font; API declaration: createPathForGlyph(index: number): Path; Difference: 401 | Class Name: Font; API declaration: createPathForGlyph(index: number): Path; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Font; API declaration: getBounds(glyphs: Array<number>): Array<common2D.Rect>; Difference: 401 | Class Name: Font; API declaration: getBounds(glyphs: Array<number>): Array<common2D.Rect>; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: PathEffect; API declaration: static createDiscretePathEffect(segLength: number, dev: number, seedAssist?: number): PathEffect; Difference: 401 | Class Name: PathEffect; API declaration: static createDiscretePathEffect(segLength: number, dev: number, seedAssist?: number): PathEffect; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: PathEffect; API declaration: static createComposePathEffect(outer: PathEffect, inner: PathEffect): PathEffect; Difference: 401 | Class Name: PathEffect; API declaration: static createComposePathEffect(outer: PathEffect, inner: PathEffect): PathEffect; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: PathEffect; API declaration: static createSumPathEffect(firstPathEffect: PathEffect, secondPathEffect: PathEffect): PathEffect; Difference: 401 | Class Name: PathEffect; API declaration: static createSumPathEffect(firstPathEffect: PathEffect, secondPathEffect: PathEffect): PathEffect; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: Pen; API declaration: setColor(color: number): void; Difference: 401 | Class Name: Pen; API declaration: setColor(color: number): void; Difference: NA | api/@ohos.graphics.drawing.d.ts |
| Error code deleted | Class Name: TextLine; API declaration: createTruncatedLine(width: number, ellipsisMode: EllipsisMode, ellipsis: string): TextLine; Difference: 401 | Class Name: TextLine; API declaration: createTruncatedLine(width: number, ellipsisMode: EllipsisMode, ellipsis: string): TextLine; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: TextLine; API declaration: getStringIndexForPosition(point: common2D.Point): number; Difference: 401 | Class Name: TextLine; API declaration: getStringIndexForPosition(point: common2D.Point): number; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: TextLine; API declaration: getOffsetForStringIndex(index: number): number; Difference: 401 | Class Name: TextLine; API declaration: getOffsetForStringIndex(index: number): number; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: TextLine; API declaration: enumerateCaretOffsets(callback: CaretOffsetsCallback): void; Difference: 401 | Class Name: TextLine; API declaration: enumerateCaretOffsets(callback: CaretOffsetsCallback): void; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: TextLine; API declaration: getAlignmentOffset(alignmentFactor: number, alignmentWidth: number): number; Difference: 401 | Class Name: TextLine; API declaration: getAlignmentOffset(alignmentFactor: number, alignmentWidth: number): number; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: Run; API declaration: getGlyphs(range: Range): Array<number>; Difference: 401 | Class Name: Run; API declaration: getGlyphs(range: Range): Array<number>; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: Run; API declaration: getPositions(range: Range): Array<common2D.Point>; Difference: 401 | Class Name: Run; API declaration: getPositions(range: Range): Array<common2D.Point>; Difference: NA | api/@ohos.graphics.text.d.ts |
| Error code deleted | Class Name: Run; API declaration: getStringIndices(range?: Range): Array<number>; Difference: 401 | Class Name: Run; API declaration: getStringIndices(range?: Range): Array<number>; Difference: NA | api/@ohos.graphics.text.d.ts |
