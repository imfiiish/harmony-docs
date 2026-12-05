---
title: "oh_predicates.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-predicates-h
fileName: capi-oh-predicates-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:57:57"
---
# oh_predicates.h

#### Overview

Defines the predicates for an RDB store.

**File to include**: <database/rdb/oh_predicates.h>

**Library**: libnative_rdb_ndk.z.so

**System capability**: SystemCapability.DistributedDataManager.RelationalStore.Core

**Since**: 10

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) | OH_Predicates | Defines a **predicates** object. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_OrderType](#oh_ordertype) | OH_OrderType | Enumerates the sorting types. |

#### Functions

| Name | Description |
| --- | --- |
| [int OH_Predicates_NotLike(OH_Predicates *predicates, const char *field, const char *pattern)](#oh_predicates_notlike) | Sets **OH_Predicates** to match fields whose data type is string and whose value is not similar to the specified value. This method is similar to "Not Like" in SQL statements. |
| [int OH_Predicates_Glob(OH_Predicates *predicates, const char *field, const char *pattern)](#oh_predicates_glob) | Sets **OH_Predicates** to match the specified field (whose data type is string) whose value contains a wildcard. Unlike the "Like" method, the input parameters of this method are case-sensitive. |
| [int OH_Predicates_NotGlob(OH_Predicates *predicates, const char *field, const char *pattern)](#oh_predicates_notglob) | Sets **OH_Predicates** to not match the specified field (whose data type is string) whose value contains a wildcard. Unlike the "Not Like" method, the input parameters of this method are case-sensitive. |
| [int OH_Predicates_Having(OH_Predicates *predicates, const char *conditions, const OH_Data_Values *values)](#oh_predicates_having) | Sets an **OH_Predicates** object to filter grouped results by specified conditions. |

#### Enum Description

#### OH_OrderType

```
enum OH_OrderType
```

**Description**

Enumerates the sorting types.

**Since**: 10

| Enum Item | Description |
| --- | --- |
| ASC = 0 | Ascending order. |
| DESC = 1 | Descending order. |

#### Function Description

#### OH_Predicates_NotLike()

```
int OH_Predicates_NotLike(OH_Predicates *predicates, const char *field, const char *pattern)
```

**Description**

Sets **OH_Predicates** to match fields whose data type is string and whose value is not similar to the specified value.

This method is similar to "Not Like" in SQL statements.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. Must not be null. |
| const char *field | Column name in the database table. Must not be null. |
| const char *pattern | Specified value to be compared. Must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_Predicates_Glob()

```
int OH_Predicates_Glob(OH_Predicates *predicates, const char *field, const char *pattern)
```

**Description**

Sets **OH_Predicates** to match the specified field (whose data type is string) with value contains a wildcard.

Unlike the "Like" method, the input parameters of this method are case-sensitive.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. Must not be null. |
| const char *field | Column name in the database table. Must not be null. |
| const char *pattern | Value to match against the predicate. It must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_Predicates_NotGlob()

```
int OH_Predicates_NotGlob(OH_Predicates *predicates, const char *field, const char *pattern)
```

**Description**

Sets **OH_Predicates** to not match the specified field (whose data type is string) whose value contains a wildcard.

Unlike the "Not Like" method, the input parameters of this method are case-sensitive.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. Must not be null. |
| const char *field | Column name in the database table. Must not be null. |
| const char *pattern | Specified value to be compared. Must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates invalid parameters. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_Predicates_Having()

```
int OH_Predicates_Having(OH_Predicates *predicates, const char *conditions, const OH_Data_Values *values)
```

**Description**

Sets an **OH_Predicates** object to filter grouped results by specified conditions.

**Since**: 20

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) *predicates | Pointer to the [OH_Predicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-predicates) instance. Must not be null. |
| const char *conditions | Filter condition in the HAVING clause. Must not be null or an empty string. |
| const [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values) *values | Pointer to the [OH_Data_Values](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-values) instance. Must not be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |
