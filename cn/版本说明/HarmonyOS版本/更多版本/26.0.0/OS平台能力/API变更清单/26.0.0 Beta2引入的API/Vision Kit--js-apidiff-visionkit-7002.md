---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-7002
fileName: js-apidiff-visionkit-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:22"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| API废弃版本变更 | 类名：interactiveLiveness； API声明：enum DetectionMode 差异内容：NA | 类名：interactiveLiveness； API声明：enum DetectionMode 差异内容：26.0.0 | api/@hms.ai.interactiveLiveness.d.ts |
| API废弃版本变更 | 类名：DetectionMode； API声明：INTERACTIVE_MODE = 'INTERACTIVE_MODE' 差异内容：NA | 类名：DetectionMode； API声明：INTERACTIVE_MODE = 'INTERACTIVE_MODE' 差异内容：26.0.0 | api/@hms.ai.interactiveLiveness.d.ts |
| API废弃版本变更 | 类名：DetectionMode； API声明：SILENT_MODE = 'SILENT_MODE' 差异内容：NA | 类名：DetectionMode； API声明：SILENT_MODE = 'SILENT_MODE' 差异内容：26.0.0 | api/@hms.ai.interactiveLiveness.d.ts |
| API废弃版本变更 | 类名：InteractiveLivenessConfig； API声明：isSilentMode: DetectionMode; 差异内容：NA | 类名：InteractiveLivenessConfig； API声明：isSilentMode: DetectionMode; 差异内容：26.0.0 | api/@hms.ai.interactiveLiveness.d.ts |
| API废弃版本变更 | 类名：LivenessType； API声明：SILENT_LIVENESS = 1 差异内容：NA | 类名：LivenessType； API声明：SILENT_LIVENESS = 1 差异内容：26.0.0 | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：global； API声明：declare class DocumentScannerController 差异内容：declare class DocumentScannerController | api/@hms.ai.DocumentScanner.d.ets |
| 新增API | NA | 类名：DocumentScannerController； API声明：isSheetDetectionSupported(): boolean; 差异内容：isSheetDetectionSupported(): boolean; | api/@hms.ai.DocumentScanner.d.ets |
