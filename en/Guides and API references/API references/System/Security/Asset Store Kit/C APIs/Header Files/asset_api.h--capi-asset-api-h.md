---
title: "asset_api.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-api-h
fileName: capi-asset-api-h
lang: en
section: "Guides and API references > API references > System > Security > Asset Store Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:06"
---
# asset_api.h

#### Overview

Defines the functions for accessing assets.

**File to include**: <asset/asset_api.h>

**Library**: libasset_ndk.z.so

**System capability**: SystemCapability.Security.Asset

**Since**: 11

**Related module**: [AssetApi](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assetapi)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_Asset_Add(const Asset_Attr *attributes, uint32_t attrCnt)](#oh_asset_add) | Adds a critical asset. To set the [Asset_Tag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_tag).ASSET_TAG_IS_PERSISTENT attribute, the ohos.permission.STORE_PERSISTENT_DATA permission is required. For details about how to request the permission, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions). |
| [int32_t OH_Asset_Remove(const Asset_Attr *query, uint32_t queryCnt)](#oh_asset_remove) | Removes one or more assets. |
| [int32_t OH_Asset_Update(const Asset_Attr *query, uint32_t queryCnt, const Asset_Attr *attributesToUpdate, uint32_t updateCnt)](#oh_asset_update) | Updates an asset. |
| [int32_t OH_Asset_PreQuery(const Asset_Attr *query, uint32_t queryCnt, Asset_Blob *challenge)](#oh_asset_prequery) | Performs preprocessing for the asset query. This function is used when user authentication is required for the access to the asset. |
| [int32_t OH_Asset_Query(const Asset_Attr *query, uint32_t queryCnt, Asset_ResultSet *resultSet)](#oh_asset_query) | Queries one or more assets. |
| [int32_t OH_Asset_PostQuery(const Asset_Attr *handle, uint32_t handleCnt)](#oh_asset_postquery) | Performs postprocessing for the asset query. This function is used when user authentication is required for the access to the asset. |
| [int32_t OH_Asset_QuerySyncResult(const Asset_Attr *query, uint32_t queryCnt, Asset_SyncResult *syncResult)](#oh_asset_querysyncresult) | Queries the sync result of an asset. |
| [Asset_Attr *OH_Asset_ParseAttr(const Asset_Result *result, Asset_Tag tag)](#oh_asset_parseattr) | Parses the query result and obtains the specified attribute. |
| [void OH_Asset_FreeBlob(Asset_Blob *blob)](#oh_asset_freeblob) | Releases the memory occupied by the challenge value. |
| [void OH_Asset_FreeResultSet(Asset_ResultSet *resultSet)](#oh_asset_freeresultset) | Releases the memory occupied by the query result. |

#### Function Description

#### OH_Asset_Add()

```
int32_t OH_Asset_Add(const Asset_Attr *attributes, uint32_t attrCnt)
```

**Description**

Adds an asset.

To set the [Asset_Tag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_tag).ASSET_TAG_IS_PERSISTENT attribute, you need to apply for the ohos.permission.STORE_PERSISTENT_DATA permission. For details about how to apply, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *attributes | Attributes of the asset to add. |
| uint32_t attrCnt | Number of attributes of the asset to add. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_PERMISSION_DENIED = 201: The caller does not have the permission. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. A mandatory parameter is not specified. 2. Parameter type error. 3. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_DUPLICATED = 24000003: The asset already exists. ASSET_STATUS_MISMATCH = 24000005: The lock screen status does not match. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_DATA_CORRUPTED = 24000007: The asset is corrupted. ASSET_DATABASE_ERROR = 24000008: Database operation failed. ASSET_CRYPTO_ERROR = 24000009: Crypto operation failed. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. ASSET_FILE_OPERATION_ERROR = 24000014: File operation failed. ASSET_GET_SYSTEM_TIME_ERROR = 24000015: Failed to obtain the system time. |

#### OH_Asset_Remove()

```
int32_t OH_Asset_Remove(const Asset_Attr *query, uint32_t queryCnt)
```

**Description**

Removes one or more assets.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *query | Attributes of the asset to remove. |
| uint32_t queryCnt | Number of attributes. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. Parameter type error. 2. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_NOT_FOUND = 24000002: The asset is not found. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_DATA_CORRUPTED = 24000007: The asset is corrupted. ASSET_DATABASE_ERROR = 24000008: Database operation failed. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. ASSET_GET_SYSTEM_TIME_ERROR = 24000015: Failed to obtain the system time. |

#### OH_Asset_Update()

```
int32_t OH_Asset_Update(const Asset_Attr *query, uint32_t queryCnt, const Asset_Attr *attributesToUpdate, uint32_t updateCnt)
```

**Description**

Updates an asset.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *query | Attributes of the asset to update. |
| uint32_t queryCnt | Number of attributes to update. |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *attributesToUpdate | New attributes of the asset. |
| uint32_t updateCnt | Number of new attributes. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. A mandatory parameter is not specified. 2. Parameter type error. 3. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_NOT_FOUND = 24000002: The asset is not found. ASSET_STATUS_MISMATCH = 24000005: The lock screen status does not match. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_DATA_CORRUPTED = 24000007: The asset is corrupted. ASSET_DATABASE_ERROR = 24000008: Database operation failed. ASSET_CRYPTO_ERROR = 24000009: Crypto operation failed. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. ASSET_GET_SYSTEM_TIME_ERROR = 24000015: Failed to obtain the system time. |

#### OH_Asset_PreQuery()

```
int32_t OH_Asset_PreQuery(const Asset_Attr *query, uint32_t queryCnt, Asset_Blob *challenge)
```

**Description**

Performs preprocessing for the asset query. This API is used when user authentication is required for the access to the asset.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *query | Attributes of the asset to query. |
| uint32_t queryCnt | Number of attributes. |
| [Asset_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-blob) *challenge | Challenge value, which is used when [OH_Asset_Query](#oh_asset_query) is called. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. Parameter type error. 2. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_NOT_FOUND = 24000002: The asset is not found. ASSET_STATUS_MISMATCH = 24000005: The lock screen status does not match. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_DATA_CORRUPTED = 24000007: The asset is corrupted. ASSET_DATABASE_ERROR = 24000008: Database operation failed. ASSET_CRYPTO_ERROR = 24000009: Crypto operation failed. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. ASSET_LIMIT_EXCEEDED = 24000016: The number of cached assets exceeds the limit. ASSET_UNSUPPORTED = 24000017: The sub-function is not supported. |

#### OH_Asset_Query()

```
int32_t OH_Asset_Query(const Asset_Attr *query, uint32_t queryCnt, Asset_ResultSet *resultSet)
```

**Description**

Queries one or more assets.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *query | Attributes of the asset to query. |
| uint32_t queryCnt | Number of attributes. |
| [Asset_ResultSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-resultset) *resultSet | Array of query results. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. Parameter type error. 2. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_NOT_FOUND = 24000002: The asset is not found. ASSET_ACCESS_DENIED = 24000004: Access denied. ASSET_STATUS_MISMATCH = 24000005: The lock screen status does not match. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_DATA_CORRUPTED = 24000007: The asset is corrupted. ASSET_DATABASE_ERROR = 24000008: Database operation failed. ASSET_CRYPTO_ERROR = 24000009: Crypto operation failed. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. ASSET_UNSUPPORTED = 24000017: The sub-function is not supported. |

#### OH_Asset_PostQuery()

```
int32_t OH_Asset_PostQuery(const Asset_Attr *handle, uint32_t handleCnt)
```

**Description**

Performs postprocessing for the asset query. This API is used when user authentication is required for the access to the asset.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *handle | Handle of the query operation, including the challenge value returned by [OH_Asset_PreQuery](#oh_asset_prequery). |
| uint32_t handleCnt | Number of elements in the handle attribute set. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: Operation successful. ASSET_INVALID_ARGUMENT = 401: Parameter error. Possible causes: 1. A mandatory parameter is not specified. 2. Parameter type error. 3. Parameter verification failed. ASSET_SERVICE_UNAVAILABLE = 24000001: The asset service is unavailable. ASSET_OUT_OF_MEMORY = 24000006: Insufficient system memory. ASSET_IPC_ERROR = 24000010: IPC error. ASSET_BMS_ERROR = 24000011: The bundle manager service is abnormal. ASSET_ACCOUNT_ERROR = 24000012: The account system service is abnormal. ASSET_ACCESS_TOKEN_ERROR = 24000013: The access control service is abnormal. |

#### OH_Asset_QuerySyncResult()

```
int32_t OH_Asset_QuerySyncResult(const Asset_Attr *query, uint32_t queryCnt, Asset_SyncResult *syncResult)
```

**Description**

Queries the sync result of an asset.

**Since**: 20

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr) *query | Attributes of the asset to query the sync result. |
| uint32_t queryCnt | Number of attributes. |
| [Asset_SyncResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-syncresult) *syncResult | Sync result of the queried asset. |

**Return value**

| Type | Description |
| --- | --- |
| int32_t | [Asset_ResultCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_resultcode): ASSET_SUCCESS = 0: operation succeeded. ASSET_SERVICE_UNAVAILABLE = 24000001: critical asset service unavailable. ASSET_OUT_OF_MEMORY = 24000006: insufficient system memory. ASSET_IPC_ERROR = 24000010: process communication error. ASSET_BMS_ERROR = 24000011: package management service exception. ASSET_ACCOUNT_ERROR = 24000012: account system service exception. ASSET_ACCESS_TOKEN_ERROR = 24000013: access control service exception. ASSET_FILE_OPERATION_ERROR = 24000014: file operation failed. ASSET_PARAM_VERIFICATION_FAILED = 24000018: parameter validation failed. |

#### OH_Asset_ParseAttr()

```
Asset_Attr *OH_Asset_ParseAttr(const Asset_Result *result, Asset_Tag tag)
```

**Description**

Parses the query result and obtains the specified attribute.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| const [Asset_Result](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-result) *result | Query result returned by [OH_Asset_Query](#oh_asset_query). |
| [Asset_Tag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-asset-type-h#asset_tag) tag | Key of the attribute to obtain. |

**Return value**

| Type | Description |
| --- | --- |
| [Asset_Attr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-attr)* | If the operation succeeds, the attribute is returned in the form of Asset_Attr, which does not need to be released by the caller; otherwise, NULL is returned. |

#### OH_Asset_FreeBlob()

```
void OH_Asset_FreeBlob(Asset_Blob *blob)
```

**Description**

Releases the memory occupied by the challenge value.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| [Asset_Blob](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-blob) *blob | Challenge value returned by [OH_Asset_PreQuery](#oh_asset_prequery). |

#### OH_Asset_FreeResultSet()

```
void OH_Asset_FreeResultSet(Asset_ResultSet *resultSet)
```

**Description**

Releases the memory occupied by the query result.

**Since**: 11

**Parameters**

| Parameter | Description |
| --- | --- |
| [Asset_ResultSet](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-assettype-asset-resultset) *resultSet | Query result returned by [OH_Asset_Query](#oh_asset_query). |
