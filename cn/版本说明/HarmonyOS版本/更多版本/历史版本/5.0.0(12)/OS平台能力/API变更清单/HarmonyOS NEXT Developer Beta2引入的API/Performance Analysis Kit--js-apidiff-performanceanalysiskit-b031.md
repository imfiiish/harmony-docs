---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-b031
fileName: js-apidiff-performanceanalysiskit-b031
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 历史版本 > 5.0.0(12) > OS平台能力 > API变更清单 > HarmonyOS NEXT Developer Beta2引入的API"
updated: "2026-11-30 09:44:39"
---
# Performance Analysis Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：MemoryLimit； API声明：vmTotalHeapSize: bigint; 差异内容：vmTotalHeapSize: bigint; | api/@ohos.hidebug.d.ts |
| 新增API | NA | 类名：hidebug； API声明：type GcStats = Record<string, number>; 差异内容：type GcStats = Record<string, number>; | api/@ohos.hidebug.d.ts |
| 新增API | NA | 类名：hidebug； API声明：function getVMRuntimeStats(): GcStats; 差异内容：function getVMRuntimeStats(): GcStats; | api/@ohos.hidebug.d.ts |
| 新增API | NA | 类名：hidebug； API声明：function getVMRuntimeStat(item: string): number; 差异内容：function getVMRuntimeStat(item: string): number; | api/@ohos.hidebug.d.ts |
