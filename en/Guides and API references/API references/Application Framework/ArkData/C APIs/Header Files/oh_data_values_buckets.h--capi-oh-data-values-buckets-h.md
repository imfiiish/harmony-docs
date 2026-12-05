---
title: "oh_data_values_buckets.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-data-values-buckets-h
fileName: capi-oh-data-values-buckets-h
lang: en
section: "Guides and API references > API references > Application Framework > ArkData > C APIs > Header Files"
updated: "2026-12-02 11:57:51"
---
# oh_data_values_buckets.h

#### Overview

Defines structs, APIs, and enums related to stored data values.

**File to include**: <database/data/oh_data_values_buckets.h>

**Library**: libnative_rdb_ndk.z.so

**System capability**: SystemCapability.DistributedDataManager.RelationalStore.Core

**Since**: 18

**Related module**: [RDB](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) | OH_Data_VBuckets | Defines the **OH_Data_VBuckets** struct. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_Data_VBuckets *OH_VBuckets_Create(void)](#oh_vbuckets_create) | Creates an **OH_Data_VBuckets** instance. |
| [int OH_VBuckets_Destroy(OH_Data_VBuckets *buckets)](#oh_vbuckets_destroy) | Destroys an **OH_Data_VBuckets** instance. |
| [int OH_VBuckets_PutRow(OH_Data_VBuckets *buckets, const OH_VBucket *row)](#oh_vbuckets_putrow) | Adds data of the **OH_VBucket** type to an **OH_Data_VBuckets** instance. |
| [int OH_VBuckets_PutRows(OH_Data_VBuckets *buckets, const OH_Data_VBuckets *rows)](#oh_vbuckets_putrows) | Adds data of the **OH_Data_VBuckets** type to an **OH_Data_VBuckets** instance. |
| [int OH_VBuckets_RowCount(OH_Data_VBuckets *buckets, size_t *count)](#oh_vbuckets_rowcount) | Obtains the number of **OH_VBucket**s in an **OH_Data_VBuckets** instance. |

#### Function Description

#### OH_VBuckets_Create()

```
OH_Data_VBuckets *OH_VBuckets_Create(void)
```

**Description**

Creates an **OH_Data_VBuckets** instance.

**Since**: 18

**Returns**

| Type | Description |
| --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) * | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance if the operation is successful; **nullptr** otherwise. After use, you must call [OH_VBuckets_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-data-values-buckets-h#oh_vbuckets_destroy) to release the memory. |

#### OH_VBuckets_Destroy()

```
int OH_VBuckets_Destroy(OH_Data_VBuckets *buckets)
```

**Description**

Destroys an **OH_Data_VBuckets** instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *buckets | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_VBuckets_PutRow()

```
int OH_VBuckets_PutRow(OH_Data_VBuckets *buckets, const OH_VBucket *row)
```

**Description**

Adds data of the **OH_VBucket** type to an **OH_Data_VBuckets** instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *buckets | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |
| const [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) *row | Pointer to the [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_VBuckets_PutRows()

```
int OH_VBuckets_PutRows(OH_Data_VBuckets *buckets, const OH_Data_VBuckets *rows)
```

**Description**

Adds data of the **OH_Data_VBuckets** type to an **OH_Data_VBuckets** instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *buckets | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |
| const [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *rows | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |

#### OH_VBuckets_RowCount()

```
int OH_VBuckets_RowCount(OH_Data_VBuckets *buckets, size_t *count)
```

**Description**

Obtains the number of **OH_VBucket**s in an **OH_Data_VBuckets** instance.

**Since**: 18

**Parameters**

| Name | Description |
| --- | --- |
| [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) *buckets | Pointer to the [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |
| size_t *count | Pointer to the number of [OH_VBucket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-vbucket)s in an [OH_Data_VBuckets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rdb-oh-data-vbuckets) instance. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns an error code. **RDB_OK** indicates the operation is successful. **RDB_E_INVALID_ARGS** indicates that invalid parameters are specified. |
