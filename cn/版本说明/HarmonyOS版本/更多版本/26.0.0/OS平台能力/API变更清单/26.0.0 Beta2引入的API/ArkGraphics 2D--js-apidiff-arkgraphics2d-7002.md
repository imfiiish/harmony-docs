---
title: "ArkGraphics 2D"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkgraphics2d-7002
fileName: js-apidiff-arkgraphics2d-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:17"
---
# ArkGraphics 2D

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 枚举赋值发生改变 | 类名：TextDecorationType； API声明：LINE_THROUGH 差异内容：3 | 类名：TextDecorationType； API声明：LINE_THROUGH = 4 差异内容：4 | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：TextStyle； API声明：fontTypefaces?: Array<drawing.Typeface>; 差异内容：fontTypefaces?: Array<drawing.Typeface>; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：ParagraphStyle； API声明：punctuationOverflow?: boolean; 差异内容：punctuationOverflow?: boolean; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：FontDescriptor； API声明：languages?: Array<string>; 差异内容：languages?: Array<string>; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：FontDescriptor； API声明：fontFeatures?: Array<string>; 差异内容：fontFeatures?: Array<string>; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：Paragraph； API声明：forceReuseRasterResult(isForce: boolean): void; 差异内容：forceReuseRasterResult(isForce: boolean): void; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：Run； API声明：getTextStyle(): TextStyle; 差异内容：getTextStyle(): TextStyle; | api/@ohos.graphics.text.d.ts |
| 新增API | NA | 类名：Font； API声明：getTextPathWithFallback(text: string, byteLength: number, x: number, y: number): Path; 差异内容：getTextPathWithFallback(text: string, byteLength: number, x: number, y: number): Path; | api/@ohos.graphics.drawing.d.ts |
