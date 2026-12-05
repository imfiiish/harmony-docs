---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-b065
fileName: js-apidiff-visionkit-b065
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Beta引入的API"
updated: "2026-11-30 09:44:39"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 属性变更 | 类名：DocumentScanner； API声明：onResult: (code: number, saveType: SaveOption, uris: string[]) => void; 差异内容：(code: number, saveType: SaveOption, uris: string[]) => void | 类名：DocumentScanner； API声明：onResult: DocumentScannerResultCallback; 差异内容：DocumentScannerResultCallback | api/@hms.ai.DocumentScanner.d.ets |
| 新增API | NA | 类名：global； API声明：declare type DocumentScannerResultCallback = (code: number, saveType: SaveOption, uris: string[]) => void; 差异内容：declare type DocumentScannerResultCallback = (code: number, saveType: SaveOption, uris: string[]) => void; | api/@hms.ai.DocumentScanner.d.ets |
