---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-6021
fileName: js-apidiff-performanceanalysiskit-6021
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:08"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: hiTraceMeter; API declaration: type TraceEventListener = (traceStatus: boolean) => void; Difference: type TraceEventListener = (traceStatus: boolean) => void; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function registerTraceListener(callback: TraceEventListener): number; Difference: function registerTraceListener(callback: TraceEventListener): number; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiTraceMeter; API declaration: function unregisterTraceListener(index: number): number; Difference: function unregisterTraceListener(index: number): number; | api/@ohos.hiTraceMeter.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface MainThreadJankPolicy Difference: interface MainThreadJankPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: logType?: number; Difference: logType?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: ignoreStartupTime?: number; Difference: ignoreStartupTime?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: sampleInterval?: number; Difference: sampleInterval?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: sampleCount?: number; Difference: sampleCount?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: reportTimesPerApp?: number; Difference: reportTimesPerApp?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: MainThreadJankPolicy; API declaration: autoStopSampling?: boolean; Difference: autoStopSampling?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface CpuUsageHighPolicy Difference: interface CpuUsageHighPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: CpuUsageHighPolicy; API declaration: foregroundLoadThreshold?: number; Difference: foregroundLoadThreshold?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: CpuUsageHighPolicy; API declaration: backgroundLoadThreshold?: number; Difference: backgroundLoadThreshold?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: CpuUsageHighPolicy; API declaration: threadLoadThreshold?: number; Difference: threadLoadThreshold?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: CpuUsageHighPolicy; API declaration: perfLogCaptureCount?: number; Difference: perfLogCaptureCount?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: CpuUsageHighPolicy; API declaration: threadLoadInterval?: number; Difference: threadLoadInterval?: number; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface EventPolicy Difference: interface EventPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: mainThreadJankPolicy?: MainThreadJankPolicy; Difference: mainThreadJankPolicy?: MainThreadJankPolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: cpuUsageHighPolicy?: CpuUsageHighPolicy; Difference: cpuUsageHighPolicy?: CpuUsageHighPolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: function configEventPolicy(policy: EventPolicy): Promise<void>; Difference: function configEventPolicy(policy: EventPolicy): Promise<void>; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
