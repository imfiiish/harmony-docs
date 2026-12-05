---
title: "Pen Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-penkit-6002
fileName: js-apidiff-penkit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:20"
---
# Pen Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：HandwriteComponent； API声明：widthRatio?: number; 差异内容：widthRatio?: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：HandwriteComponent； API声明：heightRatio?: number; 差异内容：heightRatio?: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：global； API声明：interface Rect 差异内容：interface Rect | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：Rect； API声明：left: number; 差异内容：left: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：Rect； API声明：top: number; 差异内容：top: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：Rect； API声明：right: number; 差异内容：right: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 新增API | NA | 类名：Rect； API声明：bottom: number; 差异内容：bottom: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：HandwriteController； API声明：getContentRange(): Rect; 差异内容：getContentRange(): Rect; | api/@hms.stylus.HandwriteComponent.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：HandwriteController； API声明：getThumbnail(rect: Rect): Promise<PixelMap>; 差异内容：getThumbnail(rect: Rect): Promise<PixelMap>; | api/@hms.stylus.HandwriteComponent.d.ets |
