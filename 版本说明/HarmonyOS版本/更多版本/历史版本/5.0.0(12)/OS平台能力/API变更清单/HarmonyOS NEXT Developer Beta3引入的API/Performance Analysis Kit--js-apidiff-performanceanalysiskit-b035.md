---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-b035
fileName: js-apidiff-performanceanalysiskit-b035
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta3引入的API"
updated: "2026-11-30 09:44:39"
---
# Performance Analysis Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：global； API声明： declare namespace jsLeakWatcher 差异内容： declare namespace jsLeakWatcher | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| 新增API | NA | 类名：jsLeakWatcher； API声明：function enable(isEnable: boolean): void; 差异内容：function enable(isEnable: boolean): void; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| 新增API | NA | 类名：jsLeakWatcher； API声明：function watch(obj: object, msg: string): void; 差异内容：function watch(obj: object, msg: string): void; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| 新增API | NA | 类名：jsLeakWatcher； API声明：function check(): string; 差异内容：function check(): string; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| 新增API | NA | 类名：jsLeakWatcher； API声明：function dump(filePath: string): Array<string>; 差异内容：function dump(filePath: string): Array<string>; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
