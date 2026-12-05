---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-6002
fileName: js-apidiff-arkdata-6002
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta2"
updated: "2026-09-14 03:12:10"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: unifiedDataChannel; API declaration: enum Visibility Difference: enum Visibility | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Visibility; API declaration: ALL Difference: ALL | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Visibility; API declaration: OWN_PROCESS Difference: OWN_PROCESS | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: unifiedDataChannel; API declaration: interface DataLoadInfo Difference: interface DataLoadInfo | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: DataLoadInfo; API declaration: types?: Set<string>; Difference: types?: Set<string>; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: DataLoadInfo; API declaration: recordCount?: number; Difference: recordCount?: number; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: unifiedDataChannel; API declaration: type DataLoadHandler = (acceptableInfo?: DataLoadInfo) => UnifiedData \| null; Difference: type DataLoadHandler = (acceptableInfo?: DataLoadInfo) => UnifiedData \| null; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: unifiedDataChannel; API declaration: interface DataLoadParams Difference: interface DataLoadParams | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: DataLoadParams; API declaration: loadHandler: DataLoadHandler; Difference: loadHandler: DataLoadHandler; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: DataLoadParams; API declaration: dataLoadInfo: DataLoadInfo; Difference: dataLoadInfo: DataLoadInfo; | api/@ohos.data.unifiedDataChannel.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ResultSet; API declaration: getValueForFlutter(columnIndex: number): ValueType; Difference: getValueForFlutter(columnIndex: number): ValueType; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ResultSet; API declaration: getRowForFlutter(): ValuesBucket; Difference: getRowForFlutter(): ValuesBucket; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Options; API declaration: intention?: Intention; Difference: intention?: Intention; | api/@ohos.data.unifiedDataChannel.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Options; API declaration: key?: string; Difference: key?: string; | api/@ohos.data.unifiedDataChannel.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Options; API declaration: visibility?: Visibility; Difference: visibility?: Visibility; | api/@ohos.data.unifiedDataChannel.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: GetDataParams; API declaration: acceptableInfo?: DataLoadInfo; Difference: acceptableInfo?: DataLoadInfo; | api/@ohos.data.unifiedDataChannel.d.ts |
