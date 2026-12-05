---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-510
fileName: js-apidiff-visionkit-510
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.1.0(18) > OS平台能力 > API变更清单"
updated: "2026-11-30 09:44:22"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveInText', callback: Callback<void>): void; 差异内容：on(type: 'cursorMoveInText', callback: Callback<void>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveInText', callback?: ErrorCallback): void; 差异内容：off(type: 'cursorMoveInText', callback?: ErrorCallback): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：VisionImageAnalyzerController； API声明：on(type: 'cursorMoveOutText', callback: Callback<void>): void; 差异内容：on(type: 'cursorMoveOutText', callback: Callback<void>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 类新增必选属性或非同名方法 | 类名：global； API声明： 差异内容：NA | 类名：VisionImageAnalyzerController； API声明：off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; 差异内容：off(type: 'cursorMoveOutText', callback?: ErrorCallback): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：Subject； API声明：maskData?: Int32Array; 差异内容：maskData?: Int32Array; | api/@hms.ai.visionImageAnalyzer.d.ets |
