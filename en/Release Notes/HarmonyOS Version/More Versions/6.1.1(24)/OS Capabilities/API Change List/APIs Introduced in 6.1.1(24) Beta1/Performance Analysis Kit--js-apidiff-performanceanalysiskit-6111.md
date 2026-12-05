---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-6111
fileName: js-apidiff-performanceanalysiskit-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:12"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: jsLeakWatcher; API declaration: function dump(filePath: string): Array<string>; Difference: 401 | Class Name: jsLeakWatcher; API declaration: function dump(filePath: string): Array<string>; Difference: NA | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function dumpJsHeapData(filename: string, needClean: boolean): void; Difference: function dumpJsHeapData(filename: string, needClean: boolean): void; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function dumpJsRawHeapData(needGC: boolean, needClean: boolean): Promise<string>; Difference: function dumpJsRawHeapData(needGC: boolean, needClean: boolean): Promise<string>; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: interface RequestTraceConfig Difference: interface RequestTraceConfig | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RequestTraceConfig; API declaration: identifier: string; Difference: identifier: string; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RequestTraceConfig; API declaration: bufferSizeKb: number; Difference: bufferSizeKb: number; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RequestTraceConfig; API declaration: durationMs: number; Difference: durationMs: number; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RequestTraceConfig; API declaration: reserved: number; Difference: reserved: number; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function requestTrace(config: RequestTraceConfig): Promise<string>; Difference: function requestTrace(config: RequestTraceConfig): Promise<string>; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function setProcDumpInSharedOOM(enable: boolean): void; Difference: function setProcDumpInSharedOOM(enable: boolean): void; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: interface RssInfo Difference: interface RssInfo | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RssInfo; API declaration: rss: bigint; Difference: rss: bigint; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: RssInfo; API declaration: swapRss: bigint; Difference: swapRss: bigint; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function getRssInfo(): RssInfo; Difference: function getRssInfo(): RssInfo; | api/@ohos.hidebug.d.ts |
| API added | NA | Class Name: jsLeakWatcher; API declaration: export declare enum MonitorObjectType Difference: export declare enum MonitorObjectType | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: ALL = -1 Difference: ALL = -1 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: CUSTOM_COMPONENT = 1 << 0 Difference: CUSTOM_COMPONENT = 1 << 0 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: WINDOW = 1 << 1 Difference: WINDOW = 1 << 1 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: NODE_CONTAINER = 1 << 2 Difference: NODE_CONTAINER = 1 << 2 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: X_COMPONENT = 1 << 3 Difference: X_COMPONENT = 1 << 3 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: MonitorObjectType; API declaration: ABILITY = 1 << 4 Difference: ABILITY = 1 << 4 | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: jsLeakWatcher; API declaration: interface LeakWatcherConfig Difference: interface LeakWatcherConfig | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: monitorObjectTypes: MonitorObjectType; Difference: monitorObjectTypes: MonitorObjectType; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: objectUniqueIDs?: Array<number>; Difference: objectUniqueIDs?: Array<number>; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: checkInterval?: number; Difference: checkInterval?: number; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: fgLeakCountThreshold?: number; Difference: fgLeakCountThreshold?: number; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: bgLeakCountThreshold?: number; Difference: bgLeakCountThreshold?: number; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: maxStoredHeapDumps?: number; Difference: maxStoredHeapDumps?: number; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: dumpHeapWaitTimeMs?: number; Difference: dumpHeapWaitTimeMs?: number; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: LeakWatcherConfig; API declaration: exclusionList?: Array<string>; Difference: exclusionList?: Array<string>; | api/@ohos.hiviewdfx.jsLeakWatcher.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface AppCrashPolicy Difference: interface AppCrashPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: AppCrashPolicy; API declaration: pageSwitchLogEnable?: boolean; Difference: pageSwitchLogEnable?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface AppFreezePolicy Difference: interface AppFreezePolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: AppFreezePolicy; API declaration: pageSwitchLogEnable?: boolean; Difference: pageSwitchLogEnable?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface ResourceOverlimitPolicy Difference: interface ResourceOverlimitPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: ResourceOverlimitPolicy; API declaration: pageSwitchLogEnable?: boolean; Difference: pageSwitchLogEnable?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: hiAppEvent; API declaration: interface AddressSanitizerPolicy Difference: interface AddressSanitizerPolicy | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: AddressSanitizerPolicy; API declaration: pageSwitchLogEnable?: boolean; Difference: pageSwitchLogEnable?: boolean; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: appCrashPolicy?: AppCrashPolicy; Difference: appCrashPolicy?: AppCrashPolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: appFreezePolicy?: AppFreezePolicy; Difference: appFreezePolicy?: AppFreezePolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: resourceOverlimitPolicy?: ResourceOverlimitPolicy; Difference: resourceOverlimitPolicy?: ResourceOverlimitPolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
| API added | NA | Class Name: EventPolicy; API declaration: addressSanitizerPolicy?: AddressSanitizerPolicy; Difference: addressSanitizerPolicy?: AddressSanitizerPolicy; | api/@ohos.hiviewdfx.hiAppEvent.d.ts |
