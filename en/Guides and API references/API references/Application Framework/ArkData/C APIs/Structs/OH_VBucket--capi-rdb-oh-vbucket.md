---
title: "OH_VBucket"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket
fileName: capi-rdb-oh-vbucket
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Structs"
updated: "2026-12-02 11:57:10"
---
# OH_VBucket

```
typedef struct {...} OH_VBucket
```

#### Overview

Defines a struct for the types of the key and value in a KV pair.

**Since**: 10

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

**Header file**: [oh_values_bucket.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-values-bucket-h)

#### Member Variables

| Name | Description |
| --- | --- |
| int64_t id | Unique identifier of the **OH_VBucket** struct. |
| uint16_t capability | Capacity of the key-value pairs stored in the struct. |

#### Member Functions

| Name | Description |
| --- | --- |
| [int (*putText)(OH_VBucket *bucket, const char *field, const char *value)](#puttext) | Puts a char* value into the **OH_VBucket** object in the given column. |
| [int (*putInt64)(OH_VBucket *bucket, const char *field, int64_t value)](#putint64) | Puts an int64_t value into the **OH_VBucket** object in the given column. |
| [int (*putReal)(OH_VBucket *bucket, const char *field, double value)](#putreal) | Puts a double value into the **OH_VBucket** object in the given column. |
| [int (*putBlob)(OH_VBucket *bucket, const char *field, const uint8_t *value, uint32_t size)](#putblob) | Puts a const uint8_t * value into the **OH_VBucket** object in the given column. |
| [int (*putNull)(OH_VBucket *bucket, const char *field)](#putnull) | Puts a null value into the **OH_VBucket** object in the given column. |
| [int (*clear)(OH_VBucket *bucket)](#clear) | Clears an **OH_VBucket** object. |
| [int (*destroy)(OH_VBucket *bucket)](#destroy) | Destroys an **OH_VBucket** object and reclaims the memory occupied. |

#### Member Function Description

#### putText()

```
int (*putText)(OH_VBucket *bucket, const char *field, const char *value)
```

**Description**

Puts a char* value into the **OH_VBucket** object in the given column.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |
| const char *field | Column name in the database table. It must not be a null pointer. |
| const char *value | Pointer to the value to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### putInt64()

```
int (*putInt64)(OH_VBucket *bucket, const char *field, int64_t value)
```

**Description**

Puts an int64_t value into the **OH_VBucket** object in the given column.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |
| const char *field | Column name in the database table. It must not be a null pointer. |
| int64_t value | Pointer to the value to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### putReal()

```
int (*putReal)(OH_VBucket *bucket, const char *field, double value)
```

**Description**

Puts a double value into the **OH_VBucket** object in the given column.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |
| const char *field | Column name in the database table. It must not be a null pointer. |
| double value | Pointer to the value to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### putBlob()

```
int (*putBlob)(OH_VBucket *bucket, const char *field, const uint8_t *value, uint32_t size)
```

**Description**

Puts a const uint8_t * value into the **OH_VBucket** object in the given column.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |
| const char *field | Column name in the database table. It must not be a null pointer. |
| const uint8_t *value | Pointer to the value to put. |
| uint32_t size | Byte length of value. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### putNull()

```
int (*putNull)(OH_VBucket *bucket, const char *field)
```

**Description**

Puts a null value into the **OH_VBucket** object in the given column.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |
| const char *field | Column name in the database table. It must not be a null pointer. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### clear()

```
int (*clear)(OH_VBucket *bucket)
```

**Description**

Clears an **OH_VBucket** object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### destroy()

```
int (*destroy)(OH_VBucket *bucket)
```

**Description**

Destroys an **OH_VBucket** object and reclaims the memory occupied.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| OH_VBucket *bucket | Pointer to the **OH_VBucket** instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |
