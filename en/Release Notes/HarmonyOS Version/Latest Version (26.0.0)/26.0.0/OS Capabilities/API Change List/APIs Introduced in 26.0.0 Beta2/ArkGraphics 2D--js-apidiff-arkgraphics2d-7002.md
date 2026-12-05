---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-7002
fileName: js-apidiff-arkgraphics2d-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# ArkGraphics 2D

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Enumerated value assignment changed | Class Name：TextDecorationType； API declaration：LINE_THROUGH Difference：3 | Class Name：TextDecorationType； API declaration：LINE_THROUGH = 4 Difference：4 | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：TextStyle； API declaration：fontTypefaces?: Array<drawing.Typeface>; Difference：fontTypefaces?: Array<drawing.Typeface>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：ParagraphStyle； API declaration：punctuationOverflow?: boolean; Difference：punctuationOverflow?: boolean; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：FontDescriptor； API declaration：languages?: Array<string>; Difference：languages?: Array<string>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：FontDescriptor； API declaration：fontFeatures?: Array<string>; Difference：fontFeatures?: Array<string>; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Paragraph； API declaration：forceReuseRasterResult(isForce: boolean): void; Difference：forceReuseRasterResult(isForce: boolean): void; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Run； API declaration：getTextStyle(): TextStyle; Difference：getTextStyle(): TextStyle; | api/@ohos.graphics.text.d.ts |
| API added | NA | Class Name：Font； API declaration：getTextPathWithFallback(text: string, byteLength: number, x: number, y: number): Path; Difference：getTextPathWithFallback(text: string, byteLength: number, x: number, y: number): Path; | api/@ohos.graphics.drawing.d.ts |
