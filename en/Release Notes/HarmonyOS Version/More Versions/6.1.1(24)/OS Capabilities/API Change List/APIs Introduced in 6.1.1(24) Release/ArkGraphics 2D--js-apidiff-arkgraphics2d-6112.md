---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-6112
fileName: js-apidiff-arkgraphics2d-6112
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Release"
updated: "2026-09-14 03:12:09"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Widget permission changed | Class Name: uiEffect; API declaration: function createEffect(): VisualEffect; Difference: NA | Class Name: uiEffect; API declaration: function createEffect(): VisualEffect; Difference: form | api/@ohos.graphics.uiEffect.d.ts |
| Function changed | Class Name: Matrix; API declaration: isEqual(matrix: Matrix): Boolean; Difference: Boolean | Class Name: Matrix; API declaration: isEqual(matrix: Matrix): boolean; Difference: boolean | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Matrix; API declaration: invert(matrix: Matrix): Boolean; Difference: Boolean | Class Name: Matrix; API declaration: invert(matrix: Matrix): boolean; Difference: boolean | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Matrix; API declaration: isIdentity(): Boolean; Difference: Boolean | Class Name: Matrix; API declaration: isIdentity(): boolean; Difference: boolean | api/@ohos.graphics.drawing.d.ts |
| Function changed | Class Name: Canvas; API declaration: drawPixelMapMesh(pixelmap: image.PixelMap, meshWidth: number, meshHeight: number, vertices: Array<number>, vertOffset: number, colors: Array<number>, colorOffset: number): void; Difference: colors: Array<number> | Class Name: Canvas; API declaration: drawPixelMapMesh(pixelmap: image.PixelMap, meshWidth: number, meshHeight: number, vertices: Array<number>, vertOffset: number, colors: Array<number> \| null, colorOffset: number): void; Difference: colors: Array<number> \| null | api/@ohos.graphics.drawing.d.ts |
