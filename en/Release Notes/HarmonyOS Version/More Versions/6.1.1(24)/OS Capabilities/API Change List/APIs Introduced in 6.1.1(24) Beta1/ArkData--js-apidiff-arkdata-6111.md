---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-6111
fileName: js-apidiff-arkdata-6111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities > API Change List > APIs Introduced in 6.1.1(24) Beta1"
updated: "2026-09-14 03:12:09"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Function changed | Class Name: KVManager; API declaration: closeKVStore(appId: string, storeId: string): Promise<void>; Difference: NA | Class Name: KVManager; API declaration: closeKVStore(appId: string, storeId: string, kvConfig?: Options): Promise<void>; Difference: kvConfig?: Options | api/@ohos.data.distributedKVStore.d.ts |
| Function changed | Class Name: KVManager; API declaration: deleteKVStore(appId: string, storeId: string): Promise<void>; Difference: NA | Class Name: KVManager; API declaration: deleteKVStore(appId: string, storeId: string, kvConfig?: Options): Promise<void>; Difference: kvConfig?: Options | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: Options; API declaration: rootDir?: string; Difference: rootDir?: string; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: distributedKVStore; API declaration: interface BackupConfig Difference: interface BackupConfig | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: BackupConfig; API declaration: fileName: string; Difference: fileName: string; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: BackupConfig; API declaration: filePath: string; Difference: filePath: string; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: SingleKVStore; API declaration: backupEx(backupConfig: BackupConfig): Promise<void>; Difference: backupEx(backupConfig: BackupConfig): Promise<void>; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: SingleKVStore; API declaration: restoreEx(backupConfig: BackupConfig): Promise<void>; Difference: restoreEx(backupConfig: BackupConfig): Promise<void>; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: SingleKVStore; API declaration: deleteBackupEx(backupConfig: BackupConfig): Promise<void>; Difference: deleteBackupEx(backupConfig: BackupConfig): Promise<void>; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: function getRdbStoreSync(context: Context, config: StoreConfig): RdbStore; Difference: function getRdbStoreSync(context: Context, config: StoreConfig): RdbStore; | api/@ohos.data.relationalStore.d.ts |
| API updated to support for atomic services | Class Name: SystemDefinedAppItem; API declaration: get appIconId(): string; Difference: NA | Class Name: SystemDefinedAppItem; API declaration: get appIconId(): string; Difference: atomicservice | api/@ohos.data.unifiedDataChannel.d.ts |
| API updated to support for atomic services | Class Name: SystemDefinedAppItem; API declaration: get appLabelId(): string; Difference: NA | Class Name: SystemDefinedAppItem; API declaration: get appLabelId(): string; Difference: atomicservice | api/@ohos.data.unifiedDataChannel.d.ts |
