---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-6003
fileName: js-apidiff-performanceanalysiskit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:13"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: hiAppEvent; API declaration: function setEventParam(params: Record<string, ParamType>, domain: string, name?: string): Promise<void>; Difference: NA | Class Name: hiAppEvent; API declaration: function setEventParam(params: Record<string, ParamType>, domain: string, name?: string): Promise<void>; Difference: 11100001,11101001,11101002,11101004,11101005 | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function getAppNativeMemInfoAsync(): Promise<NativeMemInfo>; Difference: function getAppNativeMemInfoAsync(): Promise<NativeMemInfo>; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function getAppNativeMemInfoWithCache(forceRefresh?: boolean): NativeMemInfo; Difference: function getAppNativeMemInfoWithCache(forceRefresh?: boolean): NativeMemInfo; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: enum JsRawHeapTrimLevel Difference: enum JsRawHeapTrimLevel | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: JsRawHeapTrimLevel; API declaration: TRIM_LEVEL_1 = 0 Difference: TRIM_LEVEL_1 = 0 | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: JsRawHeapTrimLevel; API declaration: TRIM_LEVEL_2 = 1 Difference: TRIM_LEVEL_2 = 1 | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function setJsRawHeapTrimLevel(level: JsRawHeapTrimLevel): void; Difference: function setJsRawHeapTrimLevel(level: JsRawHeapTrimLevel): void; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: jsLeakWatcher; API declaration: function enableLeakWatcher(isEnabled: boolean, configs: Array<string>, callback: Callback<Array<string>>): void; Difference: function enableLeakWatcher(isEnabled: boolean, configs: Array<string>, callback: Callback<Array<string>>): void; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
