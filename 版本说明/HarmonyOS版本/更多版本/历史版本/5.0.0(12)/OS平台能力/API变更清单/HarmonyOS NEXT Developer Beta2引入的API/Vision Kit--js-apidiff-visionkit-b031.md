---
title: "Vision Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-visionkit-b031
fileName: js-apidiff-visionkit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Vision Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：interactiveLiveness； API声明：function startLivenessDetection(config: InteractiveLivenessConfig, callback: AsyncCallback<InteractiveLivenessResult \| undefined>): Promise<boolean>; 差异内容：function startLivenessDetection(config: InteractiveLivenessConfig, callback: AsyncCallback<InteractiveLivenessResult \| undefined>): Promise<boolean>; | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：InteractiveLivenessConfig； API声明：challenge?: string; 差异内容：challenge?: string; | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：InteractiveLivenessConfig； API声明：speechSwitch?: boolean; 差异内容：speechSwitch?: boolean; | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：InteractiveLivenessResult； API声明：securedImageBuffer?: ArrayBuffer; 差异内容：securedImageBuffer?: ArrayBuffer; | api/@hms.ai.interactiveLiveness.d.ts |
| 新增API | NA | 类名：InteractiveLivenessResult； API声明：certificate?: Array<string>; 差异内容：certificate?: Array<string>; | api/@hms.ai.interactiveLiveness.d.ts |
