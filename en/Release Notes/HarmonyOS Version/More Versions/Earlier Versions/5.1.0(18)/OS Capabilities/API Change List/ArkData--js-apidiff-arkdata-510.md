---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-510
fileName: js-apidiff-arkdata-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities > API Change List"
updated: "2026-09-14 03:12:10"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: preferences; API declaration: enum StorageType Difference: enum StorageType | api/@ohos.data.preferences.d.ts |
| API added | NA | Class Name: StorageType; API declaration: XML = 0 Difference: XML = 0 | api/@ohos.data.preferences.d.ts |
| API added | NA | Class Name: StorageType; API declaration: GSKV Difference: GSKV | api/@ohos.data.preferences.d.ts |
| API added | NA | Class Name: preferences; API declaration: function isStorageTypeSupported(type: StorageType): boolean; Difference: function isStorageTypeSupported(type: StorageType): boolean; | api/@ohos.data.preferences.d.ts |
| API added | NA | Class Name: Tokenizer; API declaration: CUSTOM_TOKENIZER Difference: CUSTOM_TOKENIZER | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: enum ColumnType Difference: enum ColumnType | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: NULL Difference: NULL | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: INTEGER Difference: INTEGER | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: REAL Difference: REAL | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: TEXT Difference: TEXT | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: BLOB Difference: BLOB | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: ASSET Difference: ASSET | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: ASSETS Difference: ASSETS | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: FLOAT_VECTOR Difference: FLOAT_VECTOR | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ColumnType; API declaration: UNLIMITED_INT Difference: UNLIMITED_INT | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: function isVectorSupported(): boolean; Difference: function isVectorSupported(): boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: function isTokenizerSupported(tokenizer: Tokenizer): boolean; Difference: function isTokenizerSupported(tokenizer: Tokenizer): boolean; | api/@ohos.data.relationalStore.d.ts |
| Initial version changed | Class Name: Intention; API declaration: DRAG = 'Drag' Difference: 12 | Class Name: Intention; API declaration: DRAG = 'Drag' Difference: 14 | api/@ohos.data.unifiedDataChannel.d.ts |
| Initial version changed | Class Name: unifiedDataChannel; API declaration: function setAppShareOptions(intention: Intention, shareOptions: ShareOptions): void; Difference: 12 | Class Name: unifiedDataChannel; API declaration: function setAppShareOptions(intention: Intention, shareOptions: ShareOptions): void; Difference: 14 | api/@ohos.data.unifiedDataChannel.d.ts |
| Initial version changed | Class Name: unifiedDataChannel; API declaration: function removeAppShareOptions(intention: Intention): void; Difference: 12 | Class Name: unifiedDataChannel; API declaration: function removeAppShareOptions(intention: Intention): void; Difference: 14 | api/@ohos.data.unifiedDataChannel.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ResultSet; API declaration: getColumnType(columnIdentifier: number \| string): Promise<ColumnType>; Difference: getColumnType(columnIdentifier: number \| string): Promise<ColumnType>; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ResultSet; API declaration: getColumnTypeSync(columnIdentifier: number \| string): ColumnType; Difference: getColumnTypeSync(columnIdentifier: number \| string): ColumnType; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: ResultSet; API declaration: getRows(maxCount: number, position?: number): Promise<Array<ValuesBucket>>; Difference: getRows(maxCount: number, position?: number): Promise<Array<ValuesBucket>>; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: RdbStore; API declaration: batchInsertWithConflictResolution(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): Promise<number>; Difference: batchInsertWithConflictResolution(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): Promise<number>; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: RdbStore; API declaration: batchInsertWithConflictResolutionSync(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): number; Difference: batchInsertWithConflictResolutionSync(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): number; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Transaction; API declaration: batchInsertWithConflictResolution(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): Promise<number>; Difference: batchInsertWithConflictResolution(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): Promise<number>; | api/@ohos.data.relationalStore.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Transaction; API declaration: batchInsertWithConflictResolutionSync(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): number; Difference: batchInsertWithConflictResolutionSync(table: string, values: Array<ValuesBucket>, conflict: ConflictResolution): number; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: Options; API declaration: storageType?: StorageType \| null \| undefined; Difference: storageType?: StorageType \| null \| undefined; | api/@ohos.data.preferences.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: StoreConfig; API declaration: rootDir?: string; Difference: rootDir?: string; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: StoreConfig; API declaration: vector?: boolean; Difference: vector?: boolean; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: StoreConfig; API declaration: persist?: boolean; Difference: persist?: boolean; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DistributedConfig; API declaration: asyncDownloadAsset?: boolean; Difference: asyncDownloadAsset?: boolean; | api/@ohos.data.relationalStore.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: DistributedConfig; API declaration: enableCloud?: boolean; Difference: enableCloud?: boolean; | api/@ohos.data.relationalStore.d.ts |
