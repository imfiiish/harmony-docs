---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-visionkit-5111
fileName: js-apidiff-visionkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Vision Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: CardRecognition; API declaration: callback: Callback<CallbackParam>; Difference: NA | Class Name: CardRecognition; API declaration: callback: Callback<CallbackParam>; Difference: 19 | api/@hms.ai.CardRecognition.d.ets |
| API deprecated version changed | Class Name: global; API declaration: declare interface CallbackParam Difference: NA | Class Name: global; API declaration: declare interface CallbackParam Difference: 19 | api/@hms.ai.CardRecognition.d.ets |
| API deprecated version changed | Class Name: CallbackParam; API declaration: code: number; Difference: NA | Class Name: CallbackParam; API declaration: code: number; Difference: 19 | api/@hms.ai.CardRecognition.d.ets |
| API deprecated version changed | Class Name: CallbackParam; API declaration: cardType?: CardType; Difference: NA | Class Name: CallbackParam; API declaration: cardType?: CardType; Difference: 19 | api/@hms.ai.CardRecognition.d.ets |
| API deprecated version changed | Class Name: CallbackParam; API declaration: cardInfo?: Record<string, Record<string, string>>; Difference: NA | Class Name: CallbackParam; API declaration: cardInfo?: Record<string, Record<string, string>>; Difference: 19 | api/@hms.ai.CardRecognition.d.ets |
| Error code deleted | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveInText', callback: Callback<void>): void; Difference: 1013700002,401 | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveInText', callback: Callback<void>): void; Difference: NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| Error code deleted | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveInText', callback?: ErrorCallback): void; Difference: 1013700002,401 | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveInText', callback?: Callback<void>): void; Difference: NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| Error code deleted | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveOutText', callback: Callback<void>): void; Difference: 1013700002,401 | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveOutText', callback: Callback<void>): void; Difference: NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| Error code deleted | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; Difference: 1013700002,401 | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveOutText', callback?: Callback<void>): void; Difference: NA | api/@hms.ai.visionImageAnalyzer.d.ets |
| API added | NA | Class Name: CardRecognition; API declaration: onResult: Callback<CardRecognitionResult>; Difference: onResult: Callback<CardRecognitionResult>; | api/@hms.ai.CardRecognition.d.ets |
| API added | NA | Class Name: global; API declaration: declare interface CardRecognitionResult Difference: declare interface CardRecognitionResult | api/@hms.ai.CardRecognition.d.ets |
| API added | NA | Class Name: CardRecognitionResult; API declaration: code: number; Difference: code: number; | api/@hms.ai.CardRecognition.d.ets |
| API added | NA | Class Name: CardRecognitionResult; API declaration: cardType?: CardType; Difference: cardType?: CardType; | api/@hms.ai.CardRecognition.d.ets |
| API added | NA | Class Name: CardRecognitionResult; API declaration: cardInfo?: Record<string, Record<string, string>>; Difference: cardInfo?: Record<string, Record<string, string>>; | api/@hms.ai.CardRecognition.d.ets |
| Function changed | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveInText', callback?: ErrorCallback): void; Difference: callback?: ErrorCallback | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveInText', callback?: Callback<void>): void; Difference: callback?: Callback<void> | api/@hms.ai.visionImageAnalyzer.d.ets |
| Function changed | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; Difference: callback?: ErrorCallback | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveOutText', callback?: Callback<void>): void; Difference: callback?: Callback<void> | api/@hms.ai.visionImageAnalyzer.d.ets |
