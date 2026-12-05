---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-7001
fileName: js-apidiff-arkdata-7001
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities > API Change List > APIs Introduced in 26.0.0 Beta1"
updated: "2026-09-14 03:12:05"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name：cloudData； API declaration：enum AutoSyncTriggerMode Difference：enum AutoSyncTriggerMode | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerMode； API declaration：ACCOUNT_LOGIN = 0 Difference：ACCOUNT_LOGIN = 0 | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerMode； API declaration：CLOUD_SWITCH_ON = 1 Difference：CLOUD_SWITCH_ON = 1 | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerMode； API declaration：NETWORK_RECOVER = 2 Difference：NETWORK_RECOVER = 2 | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerMode； API declaration：CLOUD_DATA_CHANGE = 3 Difference：CLOUD_DATA_CHANGE = 3 | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerMode； API declaration：USER_CHANGE = 4 Difference：USER_CHANGE = 4 | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：cloudData； API declaration：interface AutoSyncTriggerInfo Difference：interface AutoSyncTriggerInfo | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：AutoSyncTriggerInfo； API declaration：mode: AutoSyncTriggerMode; Difference：mode: AutoSyncTriggerMode; | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：cloudData； API declaration：function onAutoSyncTrigger(observer: Callback<AutoSyncTriggerInfo>): void; Difference：function onAutoSyncTrigger(observer: Callback<AutoSyncTriggerInfo>): void; | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：cloudData； API declaration：function offAutoSyncTrigger(observer?: Callback<AutoSyncTriggerInfo>): void; Difference：function offAutoSyncTrigger(observer?: Callback<AutoSyncTriggerInfo>): void; | api/@ohos.data.cloudData.d.ts |
| API added | NA | Class Name：dataShare； API declaration：enum DataProxyMaxValueLength Difference：enum DataProxyMaxValueLength | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyMaxValueLength； API declaration：MAX_LENGTH_4K = 4096 Difference：MAX_LENGTH_4K = 4096 | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyMaxValueLength； API declaration：MAX_LENGTH_100K = 102400 Difference：MAX_LENGTH_100K = 102400 | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyConfig； API declaration：maxValueLength?: DataProxyMaxValueLength; Difference：maxValueLength?: DataProxyMaxValueLength; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：DataProxyHandle； API declaration：deleteMyPublishedData(config: DataProxyConfig): Promise<DataProxyResult[]>; Difference：deleteMyPublishedData(config: DataProxyConfig): Promise<DataProxyResult[]>; | api/@ohos.data.dataShare.d.ts |
| API added | NA | Class Name：SingleKVStore； API declaration：rekey(): Promise<void>; Difference：rekey(): Promise<void>; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name：AssetStatus； API declaration：ASSET_TO_DOWNLOAD Difference：ASSET_TO_DOWNLOAD | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：ProgressCode； API declaration：STOP_CLOUD_SYNC = 8 Difference：STOP_CLOUD_SYNC = 8 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：ProgressDetails； API declaration：message?: string; Difference：message?: string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：relationalStore； API declaration：enum AssetConflictPolicy Difference：enum AssetConflictPolicy | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：AssetConflictPolicy； API declaration：CONFLICT_POLICY_DEFAULT = 0 Difference：CONFLICT_POLICY_DEFAULT = 0 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：AssetConflictPolicy； API declaration：CONFLICT_POLICY_TIME_FIRST = 1 Difference：CONFLICT_POLICY_TIME_FIRST = 1 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：AssetConflictPolicy； API declaration：CONFLICT_POLICY_TEMP_PATH = 2 Difference：CONFLICT_POLICY_TEMP_PATH = 2 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：DistributedConfig； API declaration：assetConflictPolicy?: AssetConflictPolicy; Difference：assetConflictPolicy?: AssetConflictPolicy; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：DistributedConfig； API declaration：assetTempPath?: string; Difference：assetTempPath?: string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：DistributedConfig； API declaration：assetDownloadOnDemand?: boolean; Difference：assetDownloadOnDemand?: boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：DistributedConfig； API declaration：autoSyncSwitch?: boolean; Difference：autoSyncSwitch?: boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：relationalStore； API declaration：interface CloudSyncConfig Difference：interface CloudSyncConfig | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：CloudSyncConfig； API declaration：mode: SyncMode; Difference：mode: SyncMode; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：CloudSyncConfig； API declaration：enablePredicate?: boolean; Difference：enablePredicate?: boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：CloudSyncConfig； API declaration：predicate?: RdbPredicates; Difference：predicate?: RdbPredicates; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：relationalStore； API declaration：enum SyncResultCode Difference：enum SyncResultCode | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：SUCCESS = 0 Difference：SUCCESS = 0 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：FAIL = 1 Difference：FAIL = 1 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：OFFLINE = 2 Difference：OFFLINE = 2 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：INVALID_ARGS = 3 Difference：INVALID_ARGS = 3 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：DISTRIBUTED_TABLE_NOT_SET = 4 Difference：DISTRIBUTED_TABLE_NOT_SET = 4 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：TABLE_FIELD_MISMATCH = 5 Difference：TABLE_FIELD_MISMATCH = 5 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：DISTRIBUTED_SCHEMA_MISMATCH = 6 Difference：DISTRIBUTED_SCHEMA_MISMATCH = 6 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：BUSY = 7 Difference：BUSY = 7 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：CORRUPTED = 8 Difference：CORRUPTED = 8 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：TIMEOUT = 9 Difference：TIMEOUT = 9 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：SCHEMA_CHANGED = 10 Difference：SCHEMA_CHANGED = 10 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResultCode； API declaration：CONSTRAINT_VIOLATION = 11 Difference：CONSTRAINT_VIOLATION = 11 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：relationalStore； API declaration：interface SyncResult Difference：interface SyncResult | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResult； API declaration：readonly device: string; Difference：readonly device: string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResult； API declaration：readonly code: SyncResultCode; Difference：readonly code: SyncResultCode; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：SyncResult； API declaration：readonly message: string; Difference：readonly message: string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：RdbStore； API declaration：syncEx(mode: SyncMode, predicates: RdbPredicates): Promise<Array<SyncResult>>; Difference：syncEx(mode: SyncMode, predicates: RdbPredicates): Promise<Array<SyncResult>>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：RdbStore； API declaration：cloudSyncEx(config: CloudSyncConfig, progress: Callback<ProgressDetails>): Promise<void>; Difference：cloudSyncEx(config: CloudSyncConfig, progress: Callback<ProgressDetails>): Promise<void>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：RdbStore； API declaration：stopCloudSync(): Promise<void>; Difference：stopCloudSync(): Promise<void>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name：unifiedDataChannel； API declaration：export const enum UriPermission Difference：export const enum UriPermission | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：UriPermission； API declaration：NONE = 0 Difference：NONE = 0 | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：UriPermission； API declaration：READ = 1 Difference：READ = 1 | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：UriPermission； API declaration：WRITE = 2 Difference：WRITE = 2 | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：UriPermission； API declaration：PERSIST = 3 Difference：PERSIST = 3 | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：UnifiedDataProperties； API declaration：uriAuthorizationPolicies?: Array<UriPermission>; Difference：uriAuthorizationPolicies?: Array<UriPermission>; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name：HTML； API declaration：uriAuthorizationPolicies?: Array<number>; Difference：uriAuthorizationPolicies?: Array<number>; | api/@ohos.data.uniformDataStruct.d.ts |
| API added | NA | Class Name：FileUri； API declaration：uriAuthorizationPolicies?: Array<number>; Difference：uriAuthorizationPolicies?: Array<number>; | api/@ohos.data.uniformDataStruct.d.ts |
