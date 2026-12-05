---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-6002
fileName: js-apidiff-performanceanalysiskit-6002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 6.0.0(20) > OS平台能力 > API变更清单 > 6.0.0(20) Beta2引入的API"
updated: "2026-11-30 09:44:21"
---
# Performance Analysis Kit

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增API | NA | 类名：event； API声明：const APP_KILLED: string; 差异内容：const APP_KILLED: string; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| 新增API | NA | 类名：hiAppEvent； API声明：function addProcessorFromConfig(processorName: string, configName?: string): Promise<number>; 差异内容：function addProcessorFromConfig(processorName: string, configName?: string): Promise<number>; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| 接口新增可选属性 | 类名：global； API声明： 差异内容：NA | 类名：Processor； API声明：configName?: string; 差异内容：configName?: string; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
