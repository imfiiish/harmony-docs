---
title: "Asset Store Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-assetstorekit-7001
fileName: js-apidiff-assetstorekit-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# Asset Store Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：asset； API declaration：function batchAdd(attributesArray: Array<AssetMap>): Promise<BatchResult>; Difference：function batchAdd(attributesArray: Array<AssetMap>): Promise<BatchResult>; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：asset； API declaration：function batchRemove(assetsToBeRemoved: Array<AssetMap>): Promise<void>; Difference：function batchRemove(assetsToBeRemoved: Array<AssetMap>): Promise<void>; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：asset； API declaration：function batchUpdate(sourceAttributes: Array<AssetMap>, destAttributes: Array<AssetMap>): Promise<BatchResult>; Difference：function batchUpdate(sourceAttributes: Array<AssetMap>, destAttributes: Array<AssetMap>): Promise<BatchResult>; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：asset； API declaration：interface BatchErrInfo Difference：interface BatchErrInfo | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：BatchErrInfo； API declaration：index: number; Difference：index: number; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：BatchErrInfo； API declaration：errCode: number; Difference：errCode: number; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：BatchErrInfo； API declaration：message: string; Difference：message: string; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：asset； API declaration：interface BatchResult Difference：interface BatchResult | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：BatchResult； API declaration：failedCount: number; Difference：failedCount: number; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：BatchResult； API declaration：failedErrorInfos: Array<BatchErrInfo>; Difference：failedErrorInfos: Array<BatchErrInfo>; | api/@ohos.security.asset.d.ts |
| API added | NA | Class Name：ErrorCode； API declaration：INCONSISTENT_ATTRIBUTE = 24000019 Difference：INCONSISTENT_ATTRIBUTE = 24000019 | api/@ohos.security.asset.d.ts |
