---
title: "oh_values_bucket.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-values-bucket-h
fileName: capi-oh-values-bucket-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:58:25"
---
# oh_values_bucket.h

#### Overview

Defines the types of the key and value in a KV pair.

**File to include**: <database/rdb/oh_values_bucket.h>

**Library**: libnative_rdb_ndk.z.so

**System capability**: SystemCapability.DistributedDataManager.RelationalStore.Core

**Since**: 10

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) | OH_VBucket | Defines a struct for the types of the key and value in a KV pair. |

#### Functions

| Name | Description |
| --- | --- |
| [int OH_VBucket_PutAsset(OH_VBucket *bucket, const char *field, Data_Asset *value)](#oh_vbucket_putasset) | Puts a [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) object into the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column. |
| [int OH_VBucket_PutAssets(OH_VBucket *bucket, const char *field, Data_Asset **value, uint32_t count)](#oh_vbucket_putassets) | Puts an array of [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) objects into the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column. |
| [int OH_VBucket_PutFloatVector(OH_VBucket *bucket, const char *field, const float *vec, size_t len)](#oh_vbucket_putfloatvector) | Puts a float array into an [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column. |
| [int OH_VBucket_PutUnlimitedInt(OH_VBucket *bucket, const char *field, int sign, const uint64_t *trueForm, size_t len)](#oh_vbucket_putunlimitedint) | Puts an integer of any length into an [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column. |

#### Function Description

#### OH_VBucket_PutAsset()

```
int OH_VBucket_PutAsset(OH_VBucket *bucket, const char *field, Data_Asset *value)
```

**Description**

Puts a [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) object into the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *bucket | Pointer to the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) instance. |
| const char *field | Column name in the database table, which must not be empty. |
| [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) *value | Pointer to the value to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

#### OH_VBucket_PutAssets()

```
int OH_VBucket_PutAssets(OH_VBucket *bucket, const char *field, Data_Asset **value, uint32_t count)
```

**Description**

Puts an array of [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) objects into the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *bucket | Pointer to the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) instance. |
| const char *field | Column name in the database table, which must not be empty. |
| [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) **value | Double pointer to the value to put. |
| uint32_t count | Number of elements in the [Data_Asset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-data-asset) object array passed in. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

**See**

[OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket)

#### OH_VBucket_PutFloatVector()

```
int OH_VBucket_PutFloatVector(OH_VBucket *bucket, const char *field, const float *vec, size_t len)
```

**Description**

Puts a float array into an [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *bucket | Pointer to the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) instance. |
| const char *field | Column name in the database table, which must not be empty. |
| const float *vec | Pointer to the float array to put. |
| size_t len | Length of the float array to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |

**See**

[OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket)

#### OH_VBucket_PutUnlimitedInt()

```
int OH_VBucket_PutUnlimitedInt(OH_VBucket *bucket, const char *field, int sign, const uint64_t *trueForm, size_t len)
```

**Description**

Puts an integer of any length into an [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) object in the given column.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *bucket | Pointer to the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) instance. |
| const char *field | Column name in the database table, which must not be empty. |
| int sign | Sign notation of the integer object. The value **0** indicates a positive integer, and the value **1** indicates a negative integer. |
| const uint64_t *trueForm | Pointer to the integer object to put. |
| size_t len | Length of the integer object to put. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns **RDB_OK** if the operation is successful; returns an error code otherwise. **RDB_OK** indicates that the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. For details, see [OH_Rdb_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-relational-store-error-code-h#oh_rdb_errcode). |
