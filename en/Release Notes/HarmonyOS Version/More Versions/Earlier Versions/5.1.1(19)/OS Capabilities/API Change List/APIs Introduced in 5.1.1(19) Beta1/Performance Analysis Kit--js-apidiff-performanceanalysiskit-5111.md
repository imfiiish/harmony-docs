---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-5111
fileName: js-apidiff-performanceanalysiskit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: hidebug; API declaration: function dumpJsRawHeapData(needGC?: boolean): Promise<string>; Difference: 401 | Class Name: hidebug; API declaration: function dumpJsRawHeapData(needGC?: boolean): Promise<string>; Difference: NA | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function traceByValue(level: HiTraceOutputLevel, name: string, count: number): void; Difference: function traceByValue(level: HiTraceOutputLevel, name: string, count: number): void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: enum HiTraceOutputLevel Difference: enum HiTraceOutputLevel | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: HiTraceOutputLevel; API declaration: DEBUG = 0 Difference: DEBUG = 0 | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: HiTraceOutputLevel; API declaration: INFO = 1 Difference: INFO = 1 | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: HiTraceOutputLevel; API declaration: CRITICAL = 2 Difference: CRITICAL = 2 | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: HiTraceOutputLevel; API declaration: COMMERCIAL = 3 Difference: COMMERCIAL = 3 | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: HiTraceOutputLevel; API declaration: MAX = COMMERCIAL Difference: MAX = COMMERCIAL | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function startSyncTrace(level: HiTraceOutputLevel, name: string, customArgs?: string): void; Difference: function startSyncTrace(level: HiTraceOutputLevel, name: string, customArgs?: string): void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function finishSyncTrace(level: HiTraceOutputLevel): void; Difference: function finishSyncTrace(level: HiTraceOutputLevel): void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function startAsyncTrace(level: HiTraceOutputLevel, name: string, taskId: number, customCategory: string, customArgs?: string): void; Difference: function startAsyncTrace(level: HiTraceOutputLevel, name: string, taskId: number, customCategory: string, customArgs?: string): void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function finishAsyncTrace(level: HiTraceOutputLevel, name: string, taskId: number): void; Difference: function finishAsyncTrace(level: HiTraceOutputLevel, name: string, taskId: number): void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function isTraceEnabled(): boolean; Difference: function isTraceEnabled(): boolean; | api/@ohos.hiTraceMeter.d.ts |
| API updated to support for atomic services | Class Name: global; API declaration: declare namespace hiTraceMeter Difference: NA | Class Name: global; API declaration: declare namespace hiTraceMeter Difference: atomicservice | api/@ohos.hiTraceMeter.d.ts |
| API updated to support for atomic services | Class Name: hiTraceMeter; API declaration: function startTrace(name: string, taskId: number): void; Difference: NA | Class Name: hiTraceMeter; API declaration: function startTrace(name: string, taskId: number): void; Difference: atomicservice | api/@ohos.hiTraceMeter.d.ts |
| API updated to support for atomic services | Class Name: hiTraceMeter; API declaration: function finishTrace(name: string, taskId: number): void; Difference: NA | Class Name: hiTraceMeter; API declaration: function finishTrace(name: string, taskId: number): void; Difference: atomicservice | api/@ohos.hiTraceMeter.d.ts |
| API updated to support for atomic services | Class Name: hiTraceMeter; API declaration: function traceByValue(name: string, count: number): void; Difference: NA | Class Name: hiTraceMeter; API declaration: function traceByValue(name: string, count: number): void; Difference: atomicservice | api/@ohos.hiTraceMeter.d.ts |
