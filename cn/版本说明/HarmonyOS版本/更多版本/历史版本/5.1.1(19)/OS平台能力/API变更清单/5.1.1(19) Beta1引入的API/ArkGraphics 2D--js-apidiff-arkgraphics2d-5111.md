---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-5111
fileName: js-apidiff-arkgraphics2d-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:31"
---
# ArkGraphics 2D

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 删除错误码 | 类名：Path； API声明：getSegment(forceClosed: boolean, start: number, stop: number, startWithMoveTo: boolean, dst: Path): boolean; 差异内容：401 | 类名：Path； API声明：getSegment(forceClosed: boolean, start: number, stop: number, startWithMoveTo: boolean, dst: Path): boolean; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Canvas； API声明：drawArcWithCenter(arc: common2D.Rect, startAngle: number, sweepAngle: number, useCenter: boolean): void; 差异内容：401 | 类名：Canvas； API声明：drawArcWithCenter(arc: common2D.Rect, startAngle: number, sweepAngle: number, useCenter: boolean): void; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Canvas； API声明：clear(color: common2D.Color \| number): void; 差异内容：401 | 类名：Canvas； API声明：clear(color: common2D.Color \| number): void; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Canvas； API声明：quickRejectPath(path: Path): boolean; 差异内容：401 | 类名：Canvas； API声明：quickRejectPath(path: Path): boolean; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Canvas； API声明：quickRejectRect(rect: common2D.Rect): boolean; 差异内容：401 | 类名：Canvas； API声明：quickRejectRect(rect: common2D.Rect): boolean; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Typeface； API声明：static makeFromRawFile(rawfile: Resource): Typeface; 差异内容：401 | 类名：Typeface； API声明：static makeFromRawFile(rawfile: Resource): Typeface; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Font； API声明：createPathForGlyph(index: number): Path; 差异内容：401 | 类名：Font； API声明：createPathForGlyph(index: number): Path; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Font； API声明：getBounds(glyphs: Array<number>): Array<common2D.Rect>; 差异内容：401 | 类名：Font； API声明：getBounds(glyphs: Array<number>): Array<common2D.Rect>; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：PathEffect； API声明：static createDiscretePathEffect(segLength: number, dev: number, seedAssist?: number): PathEffect; 差异内容：401 | 类名：PathEffect； API声明：static createDiscretePathEffect(segLength: number, dev: number, seedAssist?: number): PathEffect; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：PathEffect； API声明：static createComposePathEffect(outer: PathEffect, inner: PathEffect): PathEffect; 差异内容：401 | 类名：PathEffect； API声明：static createComposePathEffect(outer: PathEffect, inner: PathEffect): PathEffect; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：PathEffect； API声明：static createSumPathEffect(firstPathEffect: PathEffect, secondPathEffect: PathEffect): PathEffect; 差异内容：401 | 类名：PathEffect； API声明：static createSumPathEffect(firstPathEffect: PathEffect, secondPathEffect: PathEffect): PathEffect; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：Pen； API声明：setColor(color: number): void; 差异内容：401 | 类名：Pen； API声明：setColor(color: number): void; 差异内容：NA | api/@ohos.graphics.drawing.d.ts |
| 删除错误码 | 类名：TextLine； API声明：createTruncatedLine(width: number, ellipsisMode: EllipsisMode, ellipsis: string): TextLine; 差异内容：401 | 类名：TextLine； API声明：createTruncatedLine(width: number, ellipsisMode: EllipsisMode, ellipsis: string): TextLine; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：TextLine； API声明：getStringIndexForPosition(point: common2D.Point): number; 差异内容：401 | 类名：TextLine； API声明：getStringIndexForPosition(point: common2D.Point): number; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：TextLine； API声明：getOffsetForStringIndex(index: number): number; 差异内容：401 | 类名：TextLine； API声明：getOffsetForStringIndex(index: number): number; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：TextLine； API声明：enumerateCaretOffsets(callback: CaretOffsetsCallback): void; 差异内容：401 | 类名：TextLine； API声明：enumerateCaretOffsets(callback: CaretOffsetsCallback): void; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：TextLine； API声明：getAlignmentOffset(alignmentFactor: number, alignmentWidth: number): number; 差异内容：401 | 类名：TextLine； API声明：getAlignmentOffset(alignmentFactor: number, alignmentWidth: number): number; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：Run； API声明：getGlyphs(range: Range): Array<number>; 差异内容：401 | 类名：Run； API声明：getGlyphs(range: Range): Array<number>; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：Run； API声明：getPositions(range: Range): Array<common2D.Point>; 差异内容：401 | 类名：Run； API声明：getPositions(range: Range): Array<common2D.Point>; 差异内容：NA | api/@ohos.graphics.text.d.ts |
| 删除错误码 | 类名：Run； API声明：getStringIndices(range?: Range): Array<number>; 差异内容：401 | 类名：Run； API声明：getStringIndices(range?: Range): Array<number>; 差异内容：NA | api/@ohos.graphics.text.d.ts |
