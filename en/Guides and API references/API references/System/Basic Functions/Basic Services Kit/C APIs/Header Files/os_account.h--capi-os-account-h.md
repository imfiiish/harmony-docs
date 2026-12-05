---
title: "os_account.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-os-account-h
fileName: capi-os-account-h
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > C APIs > Header Files"
updated: "2026-12-02 12:02:33"
---
# os_account.h

#### Overview

Defines the APIs for accessing and managing OS account information.

**Library**: libos_account_ndk.so

**Header file**: <BasicServicesKit/os_account.h>

**System capability**: SystemCapability.Account.OsAccount

**Since**: 12

**Related module**: [OsAccount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-osaccount)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OsAccount_ErrCode OH_OsAccount_GetName(char *buffer, size_t buffer_size)](#oh_osaccount_getname) | Obtains the name of the OS account, to which the caller process belongs. |
| [OsAccount_ErrCode OH_OsAccount_GetNameByLocalId(int32_t localId, char *name, size_t name_size)](#oh_osaccount_getnamebylocalid) | Obtains the name of the target OS account based on its local ID. |

#### Function Description

#### OH_OsAccount_GetName()

```
OsAccount_ErrCode OH_OsAccount_GetName(char *buffer, size_t buffer_size)
```

**Description**

Obtains the name of the OS account, to which the caller process belongs.

**System capability**: SystemCapability.Account.OsAccount

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char *buffer | Pointer to the OS account name. Its minimum length is the OS account name plus the terminator (**\0**). Its maximum length is defined by **LOGIN_NAME_MAX**. |
| size_t buffer_size | Length of the OS account name. |

**Returns**

| Type | Description |
| --- | --- |
| [OsAccount_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-os-account-common-h#osaccount_errcode) | **OS_ACCOUNT_ERR_OK**: The operation is successful. **OS_ACCOUNT_ERR_INTERNAL_ERROR**: An internal error occurs. **OS_ACCOUNT_ERR_INVALID_PARAMETER**: **buffer** is a null pointer or the length of the name (including **\0**) is greater than the value of **buffer_size**. |

#### OH_OsAccount_GetNameByLocalId()

```
OsAccount_ErrCode OH_OsAccount_GetNameByLocalId(int32_t localId, char *name, size_t name_size)
```

**Description**

Obtains the name of the target OS account based on its local ID.

**Required permissions**: ohos.permission.GET_LOCAL_ACCOUNT_IDENTIFIERS

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| int32_t localId | Local ID of the target OS account. |
| char *name | Pointer to the OS account name. Its minimum length is the OS account name plus the terminator (**\0**). Its maximum length is defined by **LOGIN_NAME_MAX**. |
| size_t name_size | Length of the OS account name. |

**Returns**

| Type | Description |
| --- | --- |
| [OsAccount_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-os-account-common-h#osaccount_errcode) | **OS_ACCOUNT_ERR_OK**: The operation is successful. **OS_ACCOUNT_ERR_PERMISSION_DENIED**: Permission denied. **OS_ACCOUNT_ERR_INTERNAL_ERROR**: An internal error occurs. **OS_ACCOUNT_ERR_INVALID_PARAMETER**: **name** is a null pointer or the length of the name (including **\0**) is greater than the value of **name_size**. **OS_ACCOUNT_ERR_ACCOUNT_NOT_FOUND**: The account is not found. **OS_ACCOUNT_ERR_RESTRICTED_ACCOUNT**: The account is restricted. |
