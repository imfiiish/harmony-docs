---
title: "ArkData"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-arkdata-6101
fileName: js-apidiff-arkdata-6101
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.0(23) > OS Capabilities > API Change List > Changes Introduced in 6.1.0(23) Beta1"
updated: "2026-09-14 03:12:10"
---
# ArkData

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API model switched | Class Name: ValueType; API declaration: FLOAT Difference: NA | Class Name: ValueType; API declaration: FLOAT Difference: stagemodelonly | api/@ohos.data.distributedKVStore.d.ts |
| Error code added | Class Name: SingleKVStore; API declaration: getResultSize(query: Query, callback: AsyncCallback<number>): void; Difference: NA | Class Name: SingleKVStore; API declaration: getResultSize(query: Query, callback: AsyncCallback<number>): void; Difference: 15100004 | api/@ohos.data.distributedKVStore.d.ts |
| Error code added | Class Name: SingleKVStore; API declaration: getResultSize(query: Query): Promise<number>; Difference: NA | Class Name: SingleKVStore; API declaration: getResultSize(query: Query): Promise<number>; Difference: 15100004 | api/@ohos.data.distributedKVStore.d.ts |
| Error code added | Class Name: DeviceKVStore; API declaration: getResultSize(query: Query, callback: AsyncCallback<number>): void; Difference: NA | Class Name: DeviceKVStore; API declaration: getResultSize(query: Query, callback: AsyncCallback<number>): void; Difference: 15100004 | api/@ohos.data.distributedKVStore.d.ts |
| Error code added | Class Name: DeviceKVStore; API declaration: getResultSize(query: Query): Promise<number>; Difference: NA | Class Name: DeviceKVStore; API declaration: getResultSize(query: Query): Promise<number>; Difference: 15100004 | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: Schema; API declaration: get root(): FieldNode; Difference: get root(): FieldNode; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: Schema; API declaration: get indexes(): Array<string>; Difference: get indexes(): Array<string>; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: Schema; API declaration: get mode(): number; Difference: get mode(): number; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: Schema; API declaration: get skip(): number; Difference: get skip(): number; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: FieldNode; API declaration: get nullable(): boolean; Difference: get nullable(): boolean; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: FieldNode; API declaration: get type(): number; Difference: get type(): number; | api/@ohos.data.distributedKVStore.d.ts |
| API added | NA | Class Name: UnifiedData; API declaration: get properties(): UnifiedDataProperties; Difference: get properties(): UnifiedDataProperties; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Summary; API declaration: get summary(): Record<string, number>; Difference: get summary(): Record<string, number>; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Summary; API declaration: get totalSize(): number; Difference: get totalSize(): number; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: PlainText; API declaration: get textContent(): string; Difference: get textContent(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Hyperlink; API declaration: get url(): string; Difference: get url(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: HTML; API declaration: get htmlContent(): string; Difference: get htmlContent(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: File; API declaration: get uri(): string; Difference: get uri(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Image; API declaration: get imageUri(): string; Difference: get imageUri(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Video; API declaration: get videoUri(): string; Difference: get videoUri(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Audio; API declaration: get audioUri(): string; Difference: get audioUri(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: Folder; API declaration: get folderUri(): string; Difference: get folderUri(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedForm; API declaration: get formId(): number; Difference: get formId(): number; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedForm; API declaration: get formName(): string; Difference: get formName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedForm; API declaration: get bundleName(): string; Difference: get bundleName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedForm; API declaration: get abilityName(): string; Difference: get abilityName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedForm; API declaration: get module(): string; Difference: get module(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get appId(): string; Difference: get appId(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get appName(): string; Difference: get appName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get appIconId(): string; Difference: get appIconId(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get appLabelId(): string; Difference: get appLabelId(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get bundleName(): string; Difference: get bundleName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedAppItem; API declaration: get abilityName(): string; Difference: get abilityName(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: SystemDefinedPixelMap; API declaration: get rawData(): Uint8Array; Difference: get rawData(): Uint8Array; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: ApplicationDefinedRecord; API declaration: get applicationDefinedType(): string; Difference: get applicationDefinedType(): string; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: ApplicationDefinedRecord; API declaration: get rawData(): Uint8Array; Difference: get rawData(): Uint8Array; | api/@ohos.data.unifiedDataChannel.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get typeId(): string; Difference: get typeId(): string; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get belongingToTypes(): Array<string>; Difference: get belongingToTypes(): Array<string>; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get description(): string; Difference: get description(): string; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get referenceURL(): string; Difference: get referenceURL(): string; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get iconFile(): string; Difference: get iconFile(): string; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get filenameExtensions(): Array<string>; Difference: get filenameExtensions(): Array<string>; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: TypeDescriptor; API declaration: get mimeTypes(): Array<string>; Difference: get mimeTypes(): Array<string>; | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: notEqualTo(field: string, value: ValueType): DataSharePredicates; Difference: notEqualTo(field: string, value: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: beginWrap(): DataSharePredicates; Difference: beginWrap(): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: endWrap(): DataSharePredicates; Difference: endWrap(): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: or(): DataSharePredicates; Difference: or(): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: like(field: string, value: string): DataSharePredicates; Difference: like(field: string, value: string): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: between(field: string, low: ValueType, high: ValueType): DataSharePredicates; Difference: between(field: string, low: ValueType, high: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: notBetween(field: string, low: ValueType, high: ValueType): DataSharePredicates; Difference: notBetween(field: string, low: ValueType, high: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: greaterThan(field: string, value: ValueType): DataSharePredicates; Difference: greaterThan(field: string, value: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: lessThan(field: string, value: ValueType): DataSharePredicates; Difference: lessThan(field: string, value: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: greaterThanOrEqualTo(field: string, value: ValueType): DataSharePredicates; Difference: greaterThanOrEqualTo(field: string, value: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: lessThanOrEqualTo(field: string, value: ValueType): DataSharePredicates; Difference: lessThanOrEqualTo(field: string, value: ValueType): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: DataSharePredicates; API declaration: notIn(field: string, value: Array<ValueType>): DataSharePredicates; Difference: notIn(field: string, value: Array<ValueType>): DataSharePredicates; | api/@ohos.data.dataSharePredicates.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: type RowData = Array<ValueType>; Difference: type RowData = Array<ValueType>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: type RowsData = Array<RowData>; Difference: type RowsData = Array<RowData>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: enum DistributedTableType Difference: enum DistributedTableType | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: DistributedTableType; API declaration: DEVICE_COLLABORATION = 0 Difference: DEVICE_COLLABORATION = 0 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: DistributedTableType; API declaration: SINGLE_VERSION = 1 Difference: SINGLE_VERSION = 1 | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: DistributedConfig; API declaration: tableType?: DistributedTableType; Difference: tableType?: DistributedTableType; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: interface ReturningConfig Difference: interface ReturningConfig | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ReturningConfig; API declaration: columns: Array<string>; Difference: columns: Array<string>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ReturningConfig; API declaration: maxReturningCount?: number; Difference: maxReturningCount?: number; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: interface Result Difference: interface Result | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Result; API declaration: readonly changed: number; Difference: readonly changed: number; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Result; API declaration: readonly resultSet: LiteResultSet; Difference: readonly resultSet: LiteResultSet; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ResultSet; API declaration: getColumnNames(): Array<string>; Difference: getColumnNames(): Array<string>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ResultSet; API declaration: getCurrentRowData(): RowData; Difference: getCurrentRowData(): RowData; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: ResultSet; API declaration: getRowsData(maxCount: number, position?: number): Promise<RowsData>; Difference: getRowsData(maxCount: number, position?: number): Promise<RowsData>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: relationalStore; API declaration: class LiteResultSet Difference: class LiteResultSet | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getColumnNames(): Array<string>; Difference: getColumnNames(): Array<string>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getColumnIndex(columnName: string): number; Difference: getColumnIndex(columnName: string): number; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getColumnName(columnIndex: number): string; Difference: getColumnName(columnIndex: number): string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getColumnType(columnIdentifier: number \| string): Promise<ColumnType>; Difference: getColumnType(columnIdentifier: number \| string): Promise<ColumnType>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getColumnTypeSync(columnIdentifier: number \| string): ColumnType; Difference: getColumnTypeSync(columnIdentifier: number \| string): ColumnType; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: goToNextRow(): boolean; Difference: goToNextRow(): boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getBlob(columnIndex: number): Uint8Array; Difference: getBlob(columnIndex: number): Uint8Array; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getString(columnIndex: number): string; Difference: getString(columnIndex: number): string; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getLong(columnIndex: number): number; Difference: getLong(columnIndex: number): number; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getDouble(columnIndex: number): number; Difference: getDouble(columnIndex: number): number; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getAsset(columnIndex: number): Asset; Difference: getAsset(columnIndex: number): Asset; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getAssets(columnIndex: number): Assets; Difference: getAssets(columnIndex: number): Assets; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getValue(columnIndex: number): ValueType; Difference: getValue(columnIndex: number): ValueType; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getRow(): ValuesBucket; Difference: getRow(): ValuesBucket; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getRows(maxCount: number, position?: number): Promise<Array<ValuesBucket>>; Difference: getRows(maxCount: number, position?: number): Promise<Array<ValuesBucket>>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getCurrentRowData(): RowData; Difference: getCurrentRowData(): RowData; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: getRowsData(maxCount: number, position?: number): Promise<RowsData>; Difference: getRowsData(maxCount: number, position?: number): Promise<RowsData>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: isColumnNull(columnIndex: number): boolean; Difference: isColumnNull(columnIndex: number): boolean; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: LiteResultSet; API declaration: close(): void; Difference: close(): void; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: batchInsertWithReturning(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; Difference: batchInsertWithReturning(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: batchInsertWithReturningSync(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Result; Difference: batchInsertWithReturningSync(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: updateWithReturning(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; Difference: updateWithReturning(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: updateWithReturningSync(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Result; Difference: updateWithReturningSync(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: deleteWithReturning(predicates: RdbPredicates, config: ReturningConfig): Promise<Result>; Difference: deleteWithReturning(predicates: RdbPredicates, config: ReturningConfig): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: deleteWithReturningSync(predicates: RdbPredicates, config: ReturningConfig): Result; Difference: deleteWithReturningSync(predicates: RdbPredicates, config: ReturningConfig): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: queryWithoutRowCount(predicates: RdbPredicates, columns?: Array<string>): Promise<LiteResultSet>; Difference: queryWithoutRowCount(predicates: RdbPredicates, columns?: Array<string>): Promise<LiteResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: queryWithoutRowCountSync(predicates: RdbPredicates, columns?: Array<string>): LiteResultSet; Difference: queryWithoutRowCountSync(predicates: RdbPredicates, columns?: Array<string>): LiteResultSet; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: querySqlWithoutRowCount(sql: string, bindArgs?: Array<ValueType>): Promise<LiteResultSet>; Difference: querySqlWithoutRowCount(sql: string, bindArgs?: Array<ValueType>): Promise<LiteResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: RdbStore; API declaration: querySqlWithoutRowCountSync(sql: string, bindArgs?: Array<ValueType>): LiteResultSet; Difference: querySqlWithoutRowCountSync(sql: string, bindArgs?: Array<ValueType>): LiteResultSet; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: batchInsertWithReturning(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; Difference: batchInsertWithReturning(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: batchInsertWithReturningSync(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Result; Difference: batchInsertWithReturningSync(table: string, values: Array<ValuesBucket>, config: ReturningConfig, conflict?: ConflictResolution): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: updateWithReturning(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; Difference: updateWithReturning(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: updateWithReturningSync(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Result; Difference: updateWithReturningSync(values: ValuesBucket, predicates: RdbPredicates, config: ReturningConfig, conflict?: ConflictResolution): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: deleteWithReturning(predicates: RdbPredicates, config: ReturningConfig): Promise<Result>; Difference: deleteWithReturning(predicates: RdbPredicates, config: ReturningConfig): Promise<Result>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: deleteWithReturningSync(predicates: RdbPredicates, config: ReturningConfig): Result; Difference: deleteWithReturningSync(predicates: RdbPredicates, config: ReturningConfig): Result; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: queryWithoutRowCount(predicates: RdbPredicates, columns?: Array<string>): Promise<LiteResultSet>; Difference: queryWithoutRowCount(predicates: RdbPredicates, columns?: Array<string>): Promise<LiteResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: queryWithoutRowCountSync(predicates: RdbPredicates, columns?: Array<string>): LiteResultSet; Difference: queryWithoutRowCountSync(predicates: RdbPredicates, columns?: Array<string>): LiteResultSet; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: querySqlWithoutRowCount(sql: string, bindArgs?: Array<ValueType>): Promise<LiteResultSet>; Difference: querySqlWithoutRowCount(sql: string, bindArgs?: Array<ValueType>): Promise<LiteResultSet>; | api/@ohos.data.relationalStore.d.ts |
| API added | NA | Class Name: Transaction; API declaration: querySqlWithoutRowCountSync(sql: string, bindArgs?: Array<ValueType>): LiteResultSet; Difference: querySqlWithoutRowCountSync(sql: string, bindArgs?: Array<ValueType>): LiteResultSet; | api/@ohos.data.relationalStore.d.ts |
| API deleted | Class Name: Schema; API declaration: root: FieldNode; Difference: root: FieldNode; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: Schema; API declaration: indexes: Array<string>; Difference: indexes: Array<string>; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: Schema; API declaration: mode: number; Difference: mode: number; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: Schema; API declaration: skip: number; Difference: skip: number; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: FieldNode; API declaration: nullable: boolean; Difference: nullable: boolean; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: FieldNode; API declaration: type: number; Difference: type: number; | NA | api/@ohos.data.distributedKVStore.d.ts |
| API deleted | Class Name: UnifiedData; API declaration: properties: UnifiedDataProperties; Difference: properties: UnifiedDataProperties; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Summary; API declaration: summary: Record<string, number>; Difference: summary: Record<string, number>; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Summary; API declaration: totalSize: number; Difference: totalSize: number; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: PlainText; API declaration: textContent: string; Difference: textContent: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Hyperlink; API declaration: url: string; Difference: url: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: HTML; API declaration: htmlContent: string; Difference: htmlContent: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: File; API declaration: uri: string; Difference: uri: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Image; API declaration: imageUri: string; Difference: imageUri: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Video; API declaration: videoUri: string; Difference: videoUri: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Audio; API declaration: audioUri: string; Difference: audioUri: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: Folder; API declaration: folderUri: string; Difference: folderUri: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedForm; API declaration: formId: number; Difference: formId: number; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedForm; API declaration: formName: string; Difference: formName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedForm; API declaration: bundleName: string; Difference: bundleName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedForm; API declaration: abilityName: string; Difference: abilityName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedForm; API declaration: module: string; Difference: module: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: appId: string; Difference: appId: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: appName: string; Difference: appName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: appIconId: string; Difference: appIconId: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: appLabelId: string; Difference: appLabelId: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: bundleName: string; Difference: bundleName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedAppItem; API declaration: abilityName: string; Difference: abilityName: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: SystemDefinedPixelMap; API declaration: rawData: Uint8Array; Difference: rawData: Uint8Array; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: ApplicationDefinedRecord; API declaration: applicationDefinedType: string; Difference: applicationDefinedType: string; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: ApplicationDefinedRecord; API declaration: rawData: Uint8Array; Difference: rawData: Uint8Array; | NA | api/@ohos.data.unifiedDataChannel.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: typeId: string; Difference: typeId: string; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: belongingToTypes: Array<string>; Difference: belongingToTypes: Array<string>; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: description: string; Difference: description: string; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: referenceURL: string; Difference: referenceURL: string; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: iconFile: string; Difference: iconFile: string; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: filenameExtensions: Array<string>; Difference: filenameExtensions: Array<string>; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
| API deleted | Class Name: TypeDescriptor; API declaration: mimeTypes: Array<string>; Difference: mimeTypes: Array<string>; | NA | api/@ohos.data.uniformTypeDescriptor.d.ts |
