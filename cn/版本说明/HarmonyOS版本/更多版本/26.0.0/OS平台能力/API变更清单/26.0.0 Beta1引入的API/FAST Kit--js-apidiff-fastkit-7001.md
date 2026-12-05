---
title: "FAST Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-fastkit-7001
fileName: js-apidiff-fastkit-7001
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta1引入的API"
updated: "2026-11-30 09:44:20"
---
# FAST Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明：declare namespace mathPrediction 差异内容：declare namespace mathPrediction | api/@hms.fast.mathPrediction.d.ts |
| 新增API | NA | 类名：mathPrediction； API声明：interface IndexSample 差异内容：interface IndexSample | api/@hms.fast.mathPrediction.d.ts |
| 新增API | NA | 类名：IndexSample； API声明：index: number; 差异内容：index: number; | api/@hms.fast.mathPrediction.d.ts |
| 新增API | NA | 类名：IndexSample； API声明：timestamp: number; 差异内容：timestamp: number; | api/@hms.fast.mathPrediction.d.ts |
| 新增API | NA | 类名：mathPrediction； API声明：function predictIndex(samples: IndexSample[]): number; 差异内容：function predictIndex(samples: IndexSample[]): number; | api/@hms.fast.mathPrediction.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：api@hms.fast.mathPrediction.d.ts 差异内容：FASTKit | api/@hms.fast.mathPrediction.d.ts |
| 新增kit | 类名：global； API声明： 差异内容：NA | 类名：global； API声明：kits@kit.FASTKit.d.ts 差异内容：FASTKit | kits/@kit.FASTKit.d.ts |
