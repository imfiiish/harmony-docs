---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-visionkit-510
fileName: js-apidiff-visionkit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Vision Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveInText', callback: Callback<void>): void; Difference: on(type: 'cursorMoveInText', callback: Callback<void>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveInText', callback?: ErrorCallback): void; Difference: off(type: 'cursorMoveInText', callback?: ErrorCallback): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: VisionImageAnalyzerController; API declaration: on(type: 'cursorMoveOutText', callback: Callback<void>): void; Difference: on(type: 'cursorMoveOutText', callback: Callback<void>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: VisionImageAnalyzerController; API declaration: off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; Difference: off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Subject; API declaration: maskData?: Int32Array; Difference: maskData?: Int32Array; | api/@hms.ai.visionImageAnalyzer.d.ets |
