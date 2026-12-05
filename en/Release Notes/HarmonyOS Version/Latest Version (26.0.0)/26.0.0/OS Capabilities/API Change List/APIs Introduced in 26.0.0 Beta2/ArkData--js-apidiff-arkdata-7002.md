---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-7002
fileName: js-apidiff-arkdata-7002
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta2"
updated: "2026-09-14 03:12:05"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name：DataObject； API declaration：setSessionId(callback: AsyncCallback<void>): void; Difference：NA | Class Name：DataObject； API declaration：setSessionId(callback: AsyncCallback<void>): void; Difference：201 | api/@ohos.data.distributedDataObject.d.ts |
| Error code deleted | Class Name：RdbStore； API declaration：stopCloudSync(): Promise<void>; Difference：14800000 | Class Name：RdbStore； API declaration：stopCloudSync(): Promise<void>; Difference：NA | api/@ohos.data.relationalStore.d.ts |
| Permission changed | Class Name：DataObject； API declaration：setSessionId(callback: AsyncCallback<void>): void; Difference：NA | Class Name：DataObject； API declaration：setSessionId(callback: AsyncCallback<void>): void; Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 9 - 19] | api/@ohos.data.distributedDataObject.d.ts |
| Permission changed | Class Name：SubscribeType； API declaration：SUBSCRIBE_TYPE_CLOUD = 1 Difference：NA | Class Name：SubscribeType； API declaration：SUBSCRIBE_TYPE_CLOUD = 1 Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| Permission changed | Class Name：SubscribeType； API declaration：SUBSCRIBE_TYPE_CLOUD_DETAILS = 2 Difference：NA | Class Name：SubscribeType； API declaration：SUBSCRIBE_TYPE_CLOUD_DETAILS = 2 Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| Permission changed | Class Name：ChangeType； API declaration：DATA_CHANGE = 0 Difference：NA | Class Name：ChangeType； API declaration：DATA_CHANGE = 0 Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| Permission changed | Class Name：ChangeType； API declaration：ASSET_CHANGE = 1 Difference：NA | Class Name：ChangeType； API declaration：ASSET_CHANGE = 1 Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| Permission changed | Class Name：DistributedType； API declaration：DISTRIBUTED_CLOUD = 1 Difference：NA | Class Name：DistributedType； API declaration：DISTRIBUTED_CLOUD = 1 Difference：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：RdbStore； API declaration：queryByStep(sql: string, bindArgs?: Array<ValueType>): Promise<ResultSet>; Difference：queryByStep(sql: string, bindArgs?: Array<ValueType>): Promise<ResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：RdbStore； API declaration：queryByStep(predicates: RdbPredicates, columns?: Array<string>): Promise<ResultSet>; Difference：queryByStep(predicates: RdbPredicates, columns?: Array<string>): Promise<ResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：ProxyData； API declaration：isMultiValues?: boolean; Difference：isMultiValues?: boolean; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：ProxyData； API declaration：values?: Record<number, ValueType>; Difference：values?: Record<number, ValueType>; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：ProxyData； API declaration：trustProviders?: string[]; Difference：trustProviders?: string[]; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyChangeInfo； API declaration：values?: ValueType[]; Difference：values?: ValueType[]; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyHandle； API declaration：putValue(uri: string, key: number, value: ValueType, config: DataProxyConfig): Promise<void>; Difference：putValue(uri: string, key: number, value: ValueType, config: DataProxyConfig): Promise<void>; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyHandle； API declaration：removeValue(uri: string, key: number, config: DataProxyConfig): Promise<void>; Difference：removeValue(uri: string, key: number, config: DataProxyConfig): Promise<void>; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyHandle； API declaration：getValues(uri: string, config: DataProxyConfig): Promise<ValueType[]>; Difference：getValues(uri: string, config: DataProxyConfig): Promise<ValueType[]>; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：intelligence； API declaration：interface CloudModelInfo Difference：interface CloudModelInfo | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：CloudModelInfo； API declaration：modelType: string; Difference：modelType: string; | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：CloudModelInfo； API declaration：modelVersionCode?: string; Difference：modelVersionCode?: string; | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：intelligence； API declaration：enum NetworkPolicy Difference：enum NetworkPolicy | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：NetworkPolicy； API declaration：WIFI_ONLY = 0 Difference：WIFI_ONLY = 0 | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：NetworkPolicy； API declaration：WIFI_AND_CELLULAR = 1 Difference：WIFI_AND_CELLULAR = 1 | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：ModelConfig； API declaration：modelInfo?: CloudModelInfo; Difference：modelInfo?: CloudModelInfo; | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：ModelConfig； API declaration：networkPolicy?: NetworkPolicy; Difference：networkPolicy?: NetworkPolicy; | api/@ohos.data.intelligence.d.ts |
| API added | NA | Class Name：intelligence； API declaration：function getSupportedCloudModel(): Promise<Array<CloudModelInfo>>; Difference：function getSupportedCloudModel(): Promise<Array<CloudModelInfo>>; | api/@ohos.data.intelligence.d.ts |
