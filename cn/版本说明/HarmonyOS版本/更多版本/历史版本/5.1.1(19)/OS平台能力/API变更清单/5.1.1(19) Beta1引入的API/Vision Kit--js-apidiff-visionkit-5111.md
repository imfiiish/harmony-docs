---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-5111
fileName: js-apidiff-visionkit-5111
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.1(19) > OS平台能力 > API变更清单 > 5.1.1(19) Beta1引入的API"
updated: "2026-11-30 09:44:39"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：CardRecognition； API声明：callback: Callback<CallbackParam>; 差异内容：NA | 类名：CardRecognition； API声明：callback: Callback<CallbackParam>; 差异内容：19 | api/@hms.ai.CardRecognition.d.ets |
| API废弃版本变更 | 类名：global； API声明：declare interface CallbackParam 差异内容：NA | 类名：global； API声明：declare interface CallbackParam 差异内容：19 | api/@hms.ai.CardRecognition.d.ets |
| API废弃版本变更 | 类名：CallbackParam； API声明：code: number; 差异内容：NA | 类名：CallbackParam； API声明：code: number; 差异内容：19 | api/@hms.ai.CardRecognition.d.ets |
| API废弃版本变更 | 类名：CallbackParam； API声明：cardType?: CardType; 差异内容：NA | 类名：CallbackParam； API声明：cardType?: CardType; 差异内容：19 | api/@hms.ai.CardRecognition.d.ets |
| API废弃版本变更 | 类名：CallbackParam； API声明：cardInfo?: Record<string, Record<string, string>>; 差异内容：NA | 类名：CallbackParam； API声明：cardInfo?: Record<string, Record<string, string>>; 差异内容：19 | api/@hms.ai.CardRecognition.d.ets |
| 删除错误码 | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveInText', callback: Callback<void>): void; 差异内容：1013700002,401 | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveInText', callback: Callback<void>): void; 差异内容：NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| 删除错误码 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveInText', callback?: ErrorCallback): void; 差异内容：1013700002,401 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveInText', callback?: Callback<void>): void; 差异内容：NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| 删除错误码 | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveOutText', callback: Callback<void>): void; 差异内容：1013700002,401 | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveOutText', callback: Callback<void>): void; 差异内容：NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| 删除错误码 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; 差异内容：1013700002,401 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveOutText', callback?: Callback<void>): void; 差异内容：NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：CardRecognition； API声明：onResult: Callback<CardRecognitionResult>; 差异内容：onResult: Callback<CardRecognitionResult>; | api/@hms.ai.CardRecognition.d.ets |
| 新增API | NA | 类名：global； API声明：declare interface CardRecognitionResult 差异内容：declare interface CardRecognitionResult | api/@hms.ai.CardRecognition.d.ets |
| 新增API | NA | 类名：CardRecognitionResult； API声明：code: number; 差异内容：code: number; | api/@hms.ai.CardRecognition.d.ets |
| 新增API | NA | 类名：CardRecognitionResult； API声明：cardType?: CardType; 差异内容：cardType?: CardType; | api/@hms.ai.CardRecognition.d.ets |
| 新增API | NA | 类名：CardRecognitionResult； API声明：cardInfo?: Record<string, Record<string, string>>; 差异内容：cardInfo?: Record<string, Record<string, string>>; | api/@hms.ai.CardRecognition.d.ets |
| 函数变更 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveInText', callback?: ErrorCallback): void; 差异内容：callback?: ErrorCallback | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveInText', callback?: Callback<void>): void; 差异内容：callback?: Callback<void> | api/@hms.ai.visionImageAnalyzer.d.ets |
| 函数变更 | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; 差异内容：callback?: ErrorCallback | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveOutText', callback?: Callback<void>): void; 差异内容：callback?: Callback<void> | api/@hms.ai.visionImageAnalyzer.d.ets |
