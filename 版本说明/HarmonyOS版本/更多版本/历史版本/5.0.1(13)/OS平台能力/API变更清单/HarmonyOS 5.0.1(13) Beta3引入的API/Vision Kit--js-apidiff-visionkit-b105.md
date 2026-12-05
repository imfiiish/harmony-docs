---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-b105
fileName: js-apidiff-visionkit-b105
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.1(13) > OS平台能力 > API变更清单 > HarmonyOS 5.0.1(13) Beta3引入的API"
updated: "2026-11-30 09:44:39"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 错误码变更 | 类名：interactiveLiveness； API声明：function startLivenessDetection(config: InteractiveLivenessConfig): Promise<boolean>; 差异内容：1008301002 | 类名：interactiveLiveness； API声明：function startLivenessDetection(config: InteractiveLivenessConfig): Promise<boolean>; 差异内容：1008301002,201 | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：VisionImageAnalyzerController； API声明：setSubjectMenuVisibility(visible: boolean): void; 差异内容：setSubjectMenuVisibility(visible: boolean): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：VisionImageAnalyzerController； API声明：on(type: 'objectSearchPanelVisibilityChange', callback: Callback<ObjectSearchPanelVisibility>): void; 差异内容：on(type: 'objectSearchPanelVisibilityChange', callback: Callback<ObjectSearchPanelVisibility>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：VisionImageAnalyzerController； API声明：off(type: 'objectSearchPanelVisibilityChange', callback?: Callback<ObjectSearchPanelVisibility>): void; 差异内容：off(type: 'objectSearchPanelVisibilityChange', callback?: Callback<ObjectSearchPanelVisibility>): void; | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：visionImageAnalyzer； API声明： enum ObjectSearchPanelVisibility 差异内容： enum ObjectSearchPanelVisibility | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：ObjectSearchPanelVisibility； API声明：SHOW = 0 差异内容：SHOW = 0 | api/@hms.ai.visionImageAnalyzer.d.ets |
| 新增API | NA | 类名：ObjectSearchPanelVisibility； API声明：HIDE = 1 差异内容：HIDE = 1 | api/@hms.ai.visionImageAnalyzer.d.ets |
