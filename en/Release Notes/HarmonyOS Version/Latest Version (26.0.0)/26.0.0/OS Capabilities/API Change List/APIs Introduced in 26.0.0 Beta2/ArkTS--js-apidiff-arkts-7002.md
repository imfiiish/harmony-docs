---
title: "ArkTS"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkts-7002
fileName: js-apidiff-arkts-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# ArkTS

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name：ArkTSVM； API declaration：static setMultithreadingDetectionEnabled(enabled: boolean): void; Difference：NA | Class Name：ArkTSVM； API declaration：static setMultithreadingDetectionEnabled(enabled: boolean, options?: MultithreadingDetectionOptions): void; Difference：options?: MultithreadingDetectionOptions | api/@ohos.util.d.ts |
| API added | NA | Class Name：util； API declaration：interface MultithreadingDetectionOptions Difference：interface MultithreadingDetectionOptions | api/@ohos.util.d.ts |
| API added | NA | Class Name：MultithreadingDetectionOptions； API declaration：abort?: boolean; Difference：abort?: boolean; | api/@ohos.util.d.ts |
| API added | NA | Class Name：MultithreadingDetectionOptions； API declaration：frequency?: number; Difference：frequency?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name：MultithreadingDetectionOptions； API declaration：interval?: number; Difference：interval?: number; | api/@ohos.util.d.ts |
| API added | NA | Class Name：ArkTSVM； API declaration：static setTrackGlobalRef(enable: boolean): void; Difference：static setTrackGlobalRef(enable: boolean): void; | api/@ohos.util.d.ts |
| Export symbol modified | Class Name：global； API declaration：export enum Priority Difference：export enum Priority | Class Name：global； API declaration：export { ArrayList, convertxml, DedicatedWorkerGlobalScope, Deque, ErrorEvent, Event, EventListener, EventTarget, HashMap, HashSet, LightWeightMap, LightWeightSet, LinkedList, List, MessageEvent, MessageEvents, PlainArray, PostMessageOptions, Queue, Stack, ThreadWorkerGlobalScope, TreeMap, TreeSet, Vector, WorkerEventListener, WorkerEventTarget, WorkerOptions, ThreadWorkerPriority, buffer, process, taskpool, uri, url, util, worker, xml, JSON, lang, Retention, RetentionPolicy, ArkTSUtils, collections, stream, Decimal, fastbuffer, ArrayListComparatorFn, ListComparatorFn, Priority }; Difference：export { ArrayList, convertxml, DedicatedWorkerGlobalScope, Deque, ErrorEvent, Event, EventListener, EventTarget, HashMap, HashSet, LightWeightMap, LightWeightSet, LinkedList, List, MessageEvent, MessageEvents, PlainArray, PostMessageOptions, Queue, Stack, ThreadWorkerGlobalScope, TreeMap, TreeSet, Vector, WorkerEventListener, WorkerEventTarget, WorkerOptions, ThreadWorkerPriority, buffer, process, taskpool, uri, url, util, worker, xml, JSON, lang, Retention, RetentionPolicy, ArkTSUtils, collections, stream, Decimal, fastbuffer, ArrayListComparatorFn, ListComparatorFn, Priority }; | kits/@kit.ArkTS.d.ts |
