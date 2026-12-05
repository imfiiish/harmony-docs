---
title: "Performance Analysis Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-performanceanalysiskit-510
fileName: js-apidiff-performanceanalysiskit-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:13"
---
# Performance Analysis Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API deprecated version changed | Class Name: global; API declaration: declare namespace FaultLogger Difference: NA | Class Name: global; API declaration: declare namespace FaultLogger Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogger; API declaration: enum FaultType Difference: NA | Class Name: FaultLogger; API declaration: enum FaultType Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultType; API declaration: NO_SPECIFIC = 0 Difference: NA | Class Name: FaultType; API declaration: NO_SPECIFIC = 0 Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultType; API declaration: CPP_CRASH = 2 Difference: NA | Class Name: FaultType; API declaration: CPP_CRASH = 2 Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultType; API declaration: JS_CRASH = 3 Difference: NA | Class Name: FaultType; API declaration: JS_CRASH = 3 Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultType; API declaration: APP_FREEZE = 4 Difference: NA | Class Name: FaultType; API declaration: APP_FREEZE = 4 Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogger; API declaration: function query(faultType: FaultType, callback: AsyncCallback<Array<FaultLogInfo>>): void; Difference: NA | Class Name: FaultLogger; API declaration: function query(faultType: FaultType, callback: AsyncCallback<Array<FaultLogInfo>>): void; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogger; API declaration: function query(faultType: FaultType): Promise<Array<FaultLogInfo>>; Difference: NA | Class Name: FaultLogger; API declaration: function query(faultType: FaultType): Promise<Array<FaultLogInfo>>; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogger; API declaration: interface FaultLogInfo Difference: NA | Class Name: FaultLogger; API declaration: interface FaultLogInfo Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: pid: number; Difference: NA | Class Name: FaultLogInfo; API declaration: pid: number; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: uid: number; Difference: NA | Class Name: FaultLogInfo; API declaration: uid: number; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: type: FaultType; Difference: NA | Class Name: FaultLogInfo; API declaration: type: FaultType; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: timestamp: number; Difference: NA | Class Name: FaultLogInfo; API declaration: timestamp: number; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: reason: string; Difference: NA | Class Name: FaultLogInfo; API declaration: reason: string; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: module: string; Difference: NA | Class Name: FaultLogInfo; API declaration: module: string; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: summary: string; Difference: NA | Class Name: FaultLogInfo; API declaration: summary: string; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API deprecated version changed | Class Name: FaultLogInfo; API declaration: fullLog: string; Difference: NA | Class Name: FaultLogInfo; API declaration: fullLog: string; Difference: 18 | api/@ohos.faultLogger.d.ts |
| API added | NA | Class Name: hidebug; API declaration: function dumpJsRawHeapData(needGC?: boolean): Promise<string>; Difference: function dumpJsRawHeapData(needGC?: boolean): Promise<string>; | api/@ohos.hidebug.d.ts |
