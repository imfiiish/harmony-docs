---
title: "Pen Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-penkit-6002
fileName: js-apidiff-penkit-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:13"
---
# Pen Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: HandwriteComponent; API declaration: widthRatio?: number; Difference: widthRatio?: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: HandwriteComponent; API declaration: heightRatio?: number; Difference: heightRatio?: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: global; API declaration: interface Rect Difference: interface Rect | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: Rect; API declaration: left: number; Difference: left: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: Rect; API declaration: top: number; Difference: top: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: Rect; API declaration: right: number; Difference: right: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| API added | NA | Class Name: Rect; API declaration: bottom: number; Difference: bottom: number; | api/@hms.stylus.HandwriteComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: HandwriteController; API declaration: getContentRange(): Rect; Difference: getContentRange(): Rect; | api/@hms.stylus.HandwriteComponent.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: HandwriteController; API declaration: getThumbnail(rect: Rect): Promise<PixelMap>; Difference: getThumbnail(rect: Rect): Promise<PixelMap>; | api/@hms.stylus.HandwriteComponent.d.ets |
