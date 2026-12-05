---
title: "oh_rdb_transaction.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-transaction-h
fileName: capi-oh-rdb-transaction-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:58:13"
---
# oh_rdb_transaction.h

#### Overview

Defines APIs and enums related to transactions.

**File to include**: <database/rdb/oh_rdb_transaction.h>

**Library**: libnative_rdb_ndk.z.so

**System capability**: SystemCapability.DistributedDataManager.RelationalStore.Core

**Since**: 18

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) | OH_RDB_TransOptions | Defines the [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) struct. |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) | OH_Rdb_Transaction | Defines the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) struct. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_RDB_TransType](#oh_rdb_transtype) | OH_RDB_TransType | Enumerates the transaction types of an RDB store. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_RDB_TransOptions *OH_RdbTrans_CreateOptions(void)](#oh_rdbtrans_createoptions) | Creates a **TransOptions** instance. |
| [int OH_RdbTrans_DestroyOptions(OH_RDB_TransOptions *options)](#oh_rdbtrans_destroyoptions) | Destroys a **TransOptions** instance. |
| [int OH_RdbTransOption_SetType(OH_RDB_TransOptions *options, OH_RDB_TransType type)](#oh_rdbtransoption_settype) | Sets the transaction type of an RDB store. |
| [int OH_RdbTrans_Commit(OH_Rdb_Transaction *trans)](#oh_rdbtrans_commit) | Commits a transaction. |
| [int OH_RdbTrans_Rollback(OH_Rdb_Transaction *trans)](#oh_rdbtrans_rollback) | Rolls back a transaction. |
| [int OH_RdbTrans_Insert(OH_Rdb_Transaction *trans, const char *table, const OH_VBucket *row, int64_t *rowId)](#oh_rdbtrans_insert) | Inserts a row of data into a table. |
| [int OH_RdbTrans_InsertWithConflictResolution(OH_Rdb_Transaction *trans, const char *table, const OH_VBucket *row,Rdb_ConflictResolution resolution, int64_t *rowId)](#oh_rdbtrans_insertwithconflictresolution) | Inserts a row of data into a table with conflict resolutions. |
| [int OH_RdbTrans_BatchInsert(OH_Rdb_Transaction *trans, const char *table, const OH_Data_VBuckets *rows,Rdb_ConflictResolution resolution, int64_t *changes)](#oh_rdbtrans_batchinsert) | Inserts data into a table in batches. |
| [int OH_RdbTrans_Update(OH_Rdb_Transaction *trans, const OH_VBucket *row, const OH_Predicates *predicates,int64_t *changes)](#oh_rdbtrans_update) | Updates data in an RDB store based on specified conditions. |
| [int OH_RdbTrans_UpdateWithConflictResolution(OH_Rdb_Transaction *trans, const OH_VBucket *row,const OH_Predicates *predicates, Rdb_ConflictResolution resolution, int64_t *changes)](#oh_rdbtrans_updatewithconflictresolution) | Updates data in the database based on specified conditions and supports conflict resolution. |
| [int OH_RdbTrans_Delete(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, int64_t *changes)](#oh_rdbtrans_delete) | Deletes data from the database based on specified conditions. |
| [OH_Cursor *OH_RdbTrans_Query(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, const char *columns[],int len)](#oh_rdbtrans_query) | Queries data from the database based on specified conditions. |
| [OH_Cursor *OH_RdbTrans_QuerySql(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args)](#oh_rdbtrans_querysql) | Queries data from the database based on the SQL statement. |
| [int OH_RdbTrans_Execute(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args, OH_Data_Value **result)](#oh_rdbtrans_execute) | Executes an SQL statement that contains specified parameters. |
| [int OH_RdbTrans_Destroy(OH_Rdb_Transaction *trans)](#oh_rdbtrans_destroy) | Destroys a transaction object. |
| [OH_Cursor *OH_RdbTrans_QueryWithoutRowCount(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, const char * const columns[], int len)](#oh_rdbtrans_querywithoutrowcount) | Queries data from the database based on specified conditions without calculating the row count. |
| [OH_Cursor *OH_RdbTrans_QuerySqlWithoutRowCount(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args)](#oh_rdbtrans_querysqlwithoutrowcount) | Queries data from the database based on the SQL statement without calculating the row count. |
| [int OH_RdbTrans_BatchInsertWithReturning(OH_Rdb_Transaction *trans, const char *table, const OH_Data_VBuckets *rows, Rdb_ConflictResolution resolution, OH_RDB_ReturningContext *context)](#oh_rdbtrans_batchinsertwithreturning) | Inserts batch data into the target table and outputs the change information to the context. |
| [int OH_RdbTrans_UpdateWithReturning(OH_Rdb_Transaction *trans, OH_VBucket *row, OH_Predicates *predicates, Rdb_ConflictResolution resolution, OH_RDB_ReturningContext *context)](#oh_rdbtrans_updatewithreturning) | Updates data in the database based on specified conditions and outputs the change information to the context. |
| [int OH_RdbTrans_DeleteWithReturning(OH_Rdb_Transaction *trans, OH_Predicates *predicates, OH_RDB_ReturningContext *context)](#oh_rdbtrans_deletewithreturning) | Deletes data from the database based on specified conditions and outputs the change information to the context. |

#### Enum Description

#### OH_RDB_TransType

```
enum OH_RDB_TransType
```

**Description**

Enumerates the transaction types of an RDB store.

**Since**: 18

| Enum Item | Description |
| --- | --- |
| RDB_TRANS_DEFERRED = 0 | Do not start any transaction before the database is accessed for the first time. |
| RDB_TRANS_IMMEDIATE | Start new writes without waiting for the write statement once the database is connected. |
| RDB_TRANS_EXCLUSIVE | Start the write transaction immediately, similar to **RDB_TRANS_IMMEDIATE**. In WAL mode, **RDB_TRANS_EXCLUSIVE** is the same as **RDB_TRANS_IMMEDIATE**. In other log modes, **RDB_TRANS_EXCLUSIVE** prevents other database connections when the transaction is reading the database. |
| RDB_TRANS_BUTT | Maximum value of the RDB transaction type. |

#### Function Description

#### OH_RdbTrans_CreateOptions()

```
OH_RDB_TransOptions *OH_RdbTrans_CreateOptions(void)
```

**Description**

Creates a transaction configuration object.

**Since**: 18

**Returns**

| Type | Description |
| --- | --- |
| [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) * | Pointer to the [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) instance when the operation is successful. **NULL** otherwise. After use, you must release the memory through the [OH_RdbTrans_DestroyOptions](#oh_rdbtrans_destroyoptions) API. |

#### OH_RdbTrans_DestroyOptions()

```
int OH_RdbTrans_DestroyOptions(OH_RDB_TransOptions *options)
```

**Description**

Destroys a **TransOptions** instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) *options | Pointer to the [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_RdbTransOption_SetType()

```
int OH_RdbTransOption_SetType(OH_RDB_TransOptions *options, OH_RDB_TransType type)
```

**Description**

Sets the transaction type of an RDB store.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) *options | Pointer to the [OH_RDB_TransOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transoptions) instance. |
| [OH_RDB_TransType](#oh_rdb_transtype) type | Transaction type to set. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_RdbTrans_Commit()

```
int OH_RdbTrans_Commit(OH_Rdb_Transaction *trans)
```

**Description**

Commits a transaction.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. |

#### OH_RdbTrans_Rollback()

```
int OH_RdbTrans_Rollback(OH_Rdb_Transaction *trans)
```

**Description**

Rolls back a transaction.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. |

#### OH_RdbTrans_Insert()

```
int OH_RdbTrans_Insert(OH_Rdb_Transaction *trans, const char *table, const OH_VBucket *row, int64_t *rowId)
```

**Description**

Inserts a row of data into a table.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *table | Name of the target table for data insertion. |
| const [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Row of data to insert. |
| int64_t *rowId | Pointer to the row number returned. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. |

#### OH_RdbTrans_InsertWithConflictResolution()

```
int OH_RdbTrans_InsertWithConflictResolution(OH_Rdb_Transaction *trans, const char *table, const OH_VBucket *row, Rdb_ConflictResolution resolution, int64_t *rowId)
```

**Description**

Inserts a row of data into a table with conflict resolutions.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *table | Name of the target table for data insertion. |
| const [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Row of data to insert. |
| [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) resolution | Policy used to resolve file conflicts. |
| int64_t *rowId | Pointer to the row number returned. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_CONSTRAINT** indicates an SQLite error code: SQLite constraint. |

#### OH_RdbTrans_BatchInsert()

```
int OH_RdbTrans_BatchInsert(OH_Rdb_Transaction *trans, const char *table, const OH_Data_VBuckets *rows, Rdb_ConflictResolution resolution, int64_t *changes)
```

**Description**

Inserts data into a table in batches.

A maximum of 32,766 parameters can be inserted at a time. If the number of parameters exceeds this limit, the error code **RDB_E_INVALID_ARGS** is returned. The number of inserted data records multiplied by the size of the union set of all fields in the inserted data equals the number of parameters.

For example, if the size of the union set is 10, a maximum of 3,276 data records can be inserted (3276 × 10 = 32760).

Ensure that you comply with this constraint when calling this API to avoid errors caused by excessive parameters.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *table | Name of the target table for data insertion. |
| const [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *rows | An array of data to insert. |
| [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) resolution | Policy used to resolve file conflicts. |
| int64_t *changes | Pointer to the number of successful insertions. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_CONSTRAINT** indicates an SQLite error code: SQLite constraint. |

#### OH_RdbTrans_Update()

```
int OH_RdbTrans_Update(OH_Rdb_Transaction *trans, const OH_VBucket *row, const OH_Predicates *predicates, int64_t *changes)
```

**Description**

Updates data in an RDB store based on specified conditions.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Row of data to update. |
| const [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance, specifying the update conditions. |
| int64_t *changes | Output parameter, indicating the number of rows successfully updated. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. |

#### OH_RdbTrans_UpdateWithConflictResolution()

```
int OH_RdbTrans_UpdateWithConflictResolution(OH_Rdb_Transaction *trans, const OH_VBucket *row, const OH_Predicates *predicates, Rdb_ConflictResolution resolution, int64_t *changes)
```

**Description**

Updates data in the database based on specified conditions and supports conflict resolution.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Row of data to update. |
| const [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance, specifying the update conditions. |
| [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) resolution | Policy used to resolve file conflicts. |
| int64_t *changes | Pointer to the number of successful updates. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_CONSTRAINT** indicates an SQLite error code: SQLite constraint. |

#### OH_RdbTrans_Delete()

```
int OH_RdbTrans_Delete(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, int64_t *changes)
```

**Description**

Deletes data from the database based on specified conditions.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance, specifying the deletion conditions. |
| int64_t *changes | Output parameter, indicating the number of successful deletions. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. |

#### OH_RdbTrans_Query()

```
OH_Cursor *OH_RdbTrans_Query(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, const char *columns[], int len)
```

**Description**

Queries data from the database based on specified conditions.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance, specifying the query conditions. |
| const char *columns[] | Columns to query. If null is passed in, all columns are queried. |
| int len | Length of the **columns** array passed in. If **len** is greater than the actual length of the **columns** array, an out-of-bounds access occurs. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) * | Pointer to the [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) instance if the operation is successful. **NULL** if the database has been closed or the database does not respond. |

#### OH_RdbTrans_QuerySql()

```
OH_Cursor *OH_RdbTrans_QuerySql(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args)
```

**Description**

Queries data from the database based on the SQL statement.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *sql | Pointer to the SQL statement to execute. |
| const [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values) *args | Pointer to [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) * | Pointer to the [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) instance if the operation is successful. **NULL** if the database has been closed or the database does not respond. |

#### OH_RdbTrans_Execute()

```
int OH_RdbTrans_Execute(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args, OH_Data_Value **result)
```

**Description**

Executes an SQL statement that contains specified parameters.

Statements starting with comments are not supported.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *sql | Pointer to the SQL statement to execute. |
| const [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values) *args | Pointer to the parameters contained in the SQL statement. |
| OH_Data_Value **result | Double pointer to the [OH_Data_Value](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-value) instance. After the execution is complete, you must release the memory by calling [OH_Value_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-data-value-h#oh_value_destroy). |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_ERROR** indicates a common database error. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_PERM** indicates an SQLite error: access denied. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_NOMEM** indicates an SQLite: insufficient database memory. **RDB_E_SQLITE_READONLY** indicates an SQLite error: attempt to write a read-only database. **RDB_E_SQLITE_IOERR** indicates an SQLite: disk I/O error. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. |

#### OH_RdbTrans_Destroy()

```
int OH_RdbTrans_Destroy(OH_Rdb_Transaction *trans)
```

**Description**

Destroys a transaction object.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_RdbTrans_QueryWithoutRowCount()

```
OH_Cursor *OH_RdbTrans_QueryWithoutRowCount(OH_Rdb_Transaction *trans, const OH_Predicates *predicates, const char * const columns[], int len)
```

**Description**

Queries data from the database based on specified conditions without calculating the row count.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| [const OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Query conditions specified by [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates). |
| const char * const columns[] | Columns to query. If null is passed in, all columns are queried. |
| int len | Length of the input **columns** array. If **len** is greater than the actual length of the **columns** array, an out-of-bounds access will occur. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) * | Pointer to the [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) instance if the operation is successful. **NULL** if the database has been closed or the database does not respond. |

#### OH_RdbTrans_QuerySqlWithoutRowCount()

```
OH_Cursor *OH_RdbTrans_QuerySqlWithoutRowCount(OH_Rdb_Transaction *trans, const char *sql, const OH_Data_Values *args)
```

**Description**

Queries data from the database based on the SQL statement without calculating the row count.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *sql | SQL statement to execute. |
| [const OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values) *args | Pointer to [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values). |

**Returns**

| Type | Description |
| --- | --- |
| [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) * | Pointer to the [OH_Cursor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-cursor) instance if the operation is successful. **NULL** if the database has been closed or the database does not respond. |

#### OH_RdbTrans_BatchInsertWithReturning()

```
int OH_RdbTrans_BatchInsertWithReturning(OH_Rdb_Transaction *trans, const char *table, const OH_Data_VBuckets *rows, Rdb_ConflictResolution resolution, OH_RDB_ReturningContext *context)
```

**Description**

Inserts batch data into the target table and outputs the change information to the context.

A maximum of 32,766 parameters can be inserted at a time. If the number of parameters exceeds this limit, the error code **RDB_E_INVALID_ARGS** is returned.

The number of inserted data records multiplied by the size of the union set of all fields in the inserted data equals the number of parameters.

For example, if the size of the union set is 10, a maximum of 3,276 data records can be inserted (3276 × 10 = 32760).

Ensure that you comply with this constraint when calling this API to avoid errors caused by excessive parameters.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| const char *table | Name of the target table for data insertion. |
| [const OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *rows | Row of data to insert. |
| [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) resolution | [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) policy used to resolve file conflicts. **RDB_CONFLICT_FAIL** is not recommended, as an exception will be thrown upon failure and the actual change data cannot be obtained properly. |
| [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) *context | Pointer to the [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_NOT_SUPPORTED** indicates that the operation is not supported. **RDB_E_DATABASE_BUSY** indicates that the database is busy. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_IOERR** indicates an SQLite error: disk I/O error occurs. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_CONSTRAINT** indicates an SQLite error: aborted due to constraint violation. **RDB_E_SQLITE_ERROR** indicates an SQLite error. Possible causes include syntax errors. For example, the specified table or column does not exist. For details about the error codes, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_RdbTrans_UpdateWithReturning()

```
int OH_RdbTrans_UpdateWithReturning(OH_Rdb_Transaction *trans, OH_VBucket *row, OH_Predicates *predicates, Rdb_ConflictResolution resolution, OH_RDB_ReturningContext *context)
```

**Description**

Updates data in the database based on specified conditions and outputs the change information to the context.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Row of data to update. |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. |
| [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) resolution | [Rdb_ConflictResolution](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-rdb-types-h#rdb_conflictresolution) policy used to resolve file conflicts. **RDB_CONFLICT_FAIL** is not recommended, as an exception will be thrown upon failure and the actual change data cannot be obtained properly. |
| [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) *context | Pointer to the [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_NOT_SUPPORTED** indicates that the operation is not supported. **RDB_E_EMPTY_VALUES_BUCKET** indicates that the value bucket is empty. **RDB_E_DATABASE_BUSY** indicates that the database is busy. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_IOERR** indicates an SQLite error: disk I/O error occurs. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_CONSTRAINT** indicates an SQLite error: aborted due to constraint violation. **RDB_E_SQLITE_ERROR** indicates an SQLite error. Possible causes include syntax errors. For example, the specified table or column does not exist. For details about the error codes, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_RdbTrans_DeleteWithReturning()

```
int OH_RdbTrans_DeleteWithReturning(OH_Rdb_Transaction *trans, OH_Predicates *predicates, OH_RDB_ReturningContext *context)
```

**Description**

Deletes data from the database based on specified conditions and outputs the change information to the context.

**Since**: 23

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) *trans | Pointer to the [OH_Rdb_Transaction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-transaction) instance. |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. |
| [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) *context | Pointer to the [OH_RDB_ReturningContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-rdb-returningcontext) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the execution result. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. **RDB_E_WAL_SIZE_OVER_LIMIT** indicates that the size of the WAL log file exceeds the default limit. **RDB_E_NOT_SUPPORTED** indicates that the operation is not supported. **RDB_E_DATABASE_BUSY** indicates that the database is busy. **RDB_E_ALREADY_CLOSED** indicates that the database is already closed. **RDB_E_SQLITE_FULL** indicates an SQLite error: the database is full. **RDB_E_SQLITE_CORRUPT** indicates that the database is corrupted. **RDB_E_SQLITE_BUSY** indicates an SQLite error: database file locked. **RDB_E_SQLITE_LOCKED** indicates an SQLite error: database table locked. **RDB_E_SQLITE_IOERR** indicates an SQLite error: disk I/O error occurs. **RDB_E_SQLITE_TOO_BIG** indicates an SQLite error: TEXT or BLOB exceeds the size limit. **RDB_E_SQLITE_MISMATCH** indicates an SQLite error: data types mismatch. **RDB_E_SQLITE_ERROR** indicates an SQLite error. Possible causes include syntax errors. For example, the specified table or column does not exist. For details about the error codes, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |
