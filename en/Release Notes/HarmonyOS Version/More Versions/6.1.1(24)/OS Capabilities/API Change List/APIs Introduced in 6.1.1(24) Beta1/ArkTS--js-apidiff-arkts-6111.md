---
title: "ArkTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkts-6111
fileName: js-apidiff-arkts-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkTS

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code changed | Class Name: taskpool; API declaration: function execute(group: TaskGroup, priority?: Priority): Promise<Object[]>; Difference: 10200006,401 | Class Name: taskpool; API declaration: function execute(group: TaskGroup, priority?: Priority): Promise<Object[]>; Difference: 10200006,10200059 | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: taskpool; API declaration: interface Configs Difference: interface Configs | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: Configs; API declaration: priority?: Priority; Difference: priority?: Priority; | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: Configs; API declaration: timeout?: number; Difference: timeout?: number; | api/@ohos.taskpool.d.ts |
| API added | NA | Class Name: ArkTSVM; API declaration: static getAllVMHeapMemoryInfo(): Promise<HeapMemoryInfo[]>; Difference: static getAllVMHeapMemoryInfo(): Promise<HeapMemoryInfo[]>; | api/@ohos.util.d.ts |
| API added | NA | Class Name: ArkTSVM; API declaration: static onVMHeapMemoryPressure(callback: Callback<string>, heapMemoryThreshold: HeapMemoryThreshold): boolean; Difference: static onVMHeapMemoryPressure(callback: Callback<string>, heapMemoryThreshold: HeapMemoryThreshold): boolean; | api/@ohos.util.d.ts |
| API added | NA | Class Name: ArkTSVM; API declaration: static offVMHeapMemoryPressure(): void; Difference: static offVMHeapMemoryPressure(): void; | api/@ohos.util.d.ts |
| API added | NA | Class Name: util; API declaration: interface HeapMemoryThreshold Difference: interface HeapMemoryThreshold | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryThreshold; API declaration: localHeapThreshold?: number; Difference: localHeapThreshold?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryThreshold; API declaration: sharedHeapThreshold?: number; Difference: sharedHeapThreshold?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryThreshold; API declaration: processHeapThreshold?: number; Difference: processHeapThreshold?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name: util; API declaration: interface HeapMemoryInfo Difference: interface HeapMemoryInfo | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryInfo; API declaration: threadId?: number; Difference: threadId?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryInfo; API declaration: threadName?: string; Difference: threadName?: string; | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryInfo; API declaration: heapType: string; Difference: heapType: string; | api/@ohos.util.d.ts |
| API added | NA | Class Name: HeapMemoryInfo; API declaration: heapObjectSize: number; Difference: heapObjectSize: number; | api/@ohos.util.d.ts |
