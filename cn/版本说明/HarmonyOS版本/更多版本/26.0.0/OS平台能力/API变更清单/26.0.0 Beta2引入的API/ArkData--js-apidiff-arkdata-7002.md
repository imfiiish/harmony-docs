---
title: "ArkData"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-release-notes/js-apidiff-arkdata-7002
fileName: js-apidiff-arkdata-7002
lang: cn
section: "版本说明 > HarmonyOS版本 > 更多版本 > 26.0.0 > OS平台能力 > API变更清单 > 26.0.0 Beta2引入的API"
updated: "2026-11-30 09:44:17"
---
# ArkData

| 操作 | 旧版本 | 新版本 | d.ts文件 |
| --- | --- | --- | --- |
| 新增错误码 | 类名：DataObject； API声明：setSessionId(callback: AsyncCallback<void>): void; 差异内容：NA | 类名：DataObject； API声明：setSessionId(callback: AsyncCallback<void>): void; 差异内容：201 | api/@ohos.data.distributedDataObject.d.ts |
| 删除错误码 | 类名：RdbStore； API声明：stopCloudSync(): Promise<void>; 差异内容：14800000 | 类名：RdbStore； API声明：stopCloudSync(): Promise<void>; 差异内容：NA | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：DataObject； API声明：setSessionId(callback: AsyncCallback<void>): void; 差异内容：NA | 类名：DataObject； API声明：setSessionId(callback: AsyncCallback<void>): void; 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 9 - 19] | api/@ohos.data.distributedDataObject.d.ts |
| 权限变更 | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_CLOUD = 1 差异内容：NA | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_CLOUD = 1 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_CLOUD_DETAILS = 2 差异内容：NA | 类名：SubscribeType； API声明：SUBSCRIBE_TYPE_CLOUD_DETAILS = 2 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：ChangeType； API声明：DATA_CHANGE = 0 差异内容：NA | 类名：ChangeType； API声明：DATA_CHANGE = 0 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：ChangeType； API声明：ASSET_CHANGE = 1 差异内容：NA | 类名：ChangeType； API声明：ASSET_CHANGE = 1 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| 权限变更 | 类名：DistributedType； API声明：DISTRIBUTED_CLOUD = 1 差异内容：NA | 类名：DistributedType； API声明：DISTRIBUTED_CLOUD = 1 差异内容：ohos.permission.DISTRIBUTED_DATASYNC [since 10 - 11] | api/@ohos.data.relationalStore.d.ts |
| 新增API | NA | 类名：RdbStore； API声明：queryByStep(sql: string, bindArgs?: Array<ValueType>): Promise<ResultSet>; 差异内容：queryByStep(sql: string, bindArgs?: Array<ValueType>): Promise<ResultSet>; | api/@ohos.data.relationalStore.d.ts |
| 新增API | NA | 类名：RdbStore； API声明：queryByStep(predicates: RdbPredicates, columns?: Array<string>): Promise<ResultSet>; 差异内容：queryByStep(predicates: RdbPredicates, columns?: Array<string>): Promise<ResultSet>; | api/@ohos.data.relationalStore.d.ts |
| 新增API | NA | 类名：ProxyData； API声明：isMultiValues?: boolean; 差异内容：isMultiValues?: boolean; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：ProxyData； API声明：values?: Record<number, ValueType>; 差异内容：values?: Record<number, ValueType>; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：ProxyData； API声明：trustProviders?: string[]; 差异内容：trustProviders?: string[]; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：DataProxyChangeInfo； API声明：values?: ValueType[]; 差异内容：values?: ValueType[]; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：DataProxyHandle； API声明：putValue(uri: string, key: number, value: ValueType, config: DataProxyConfig): Promise<void>; 差异内容：putValue(uri: string, key: number, value: ValueType, config: DataProxyConfig): Promise<void>; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：DataProxyHandle； API声明：removeValue(uri: string, key: number, config: DataProxyConfig): Promise<void>; 差异内容：removeValue(uri: string, key: number, config: DataProxyConfig): Promise<void>; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：DataProxyHandle； API声明：getValues(uri: string, config: DataProxyConfig): Promise<ValueType[]>; 差异内容：getValues(uri: string, config: DataProxyConfig): Promise<ValueType[]>; | api/@ohos.data.dataShare.d.ts |
| 新增API | NA | 类名：intelligence； API声明：interface CloudModelInfo 差异内容：interface CloudModelInfo | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：CloudModelInfo； API声明：modelType: string; 差异内容：modelType: string; | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：CloudModelInfo； API声明：modelVersionCode?: string; 差异内容：modelVersionCode?: string; | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：intelligence； API声明：enum NetworkPolicy 差异内容：enum NetworkPolicy | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：NetworkPolicy； API声明：WIFI_ONLY = 0 差异内容：WIFI_ONLY = 0 | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：NetworkPolicy； API声明：WIFI_AND_CELLULAR = 1 差异内容：WIFI_AND_CELLULAR = 1 | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：ModelConfig； API声明：modelInfo?: CloudModelInfo; 差异内容：modelInfo?: CloudModelInfo; | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：ModelConfig； API声明：networkPolicy?: NetworkPolicy; 差异内容：networkPolicy?: NetworkPolicy; | api/@ohos.data.intelligence.d.ts |
| 新增API | NA | 类名：intelligence； API声明：function getSupportedCloudModel(): Promise<Array<CloudModelInfo>>; 差异内容：function getSupportedCloudModel(): Promise<Array<CloudModelInfo>>; | api/@ohos.data.intelligence.d.ts |
