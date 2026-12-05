---
title: "oh_environment.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-environment-h
fileName: capi-oh-environment-h
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > C APIs > Header Files"
updated: "2026-12-02 11:56:21"
---
# oh_environment.h

#### Overview

Defines the native APIs used to obtain the sandbox paths of the user files.

**Header file**: <filemanagement/environment/oh_environment.h>

**Library**: libohenvironment.so

**System capability**: SystemCapability.FileManagement.File.Environment.FolderObtain

**Device behavior differences**

- Since API version 26.0.0, this API can be called on PCs, 2-in-1 devices, and tablets only. If it is called on other device types, error code 801 is returned.
- Before API version 26.0.0, this API can be properly called on PCs/2-in-1 devices. If it is called on other devices, error code 801 is returned.

**Since**: 12

**Related module**: [Environment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-environment)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [FileManagement_ErrCode OH_Environment_GetUserDownloadDir(char **result)](#oh_environment_getuserdownloaddir) | Obtains the sandbox path of the **Download** root directory. |
| [FileManagement_ErrCode OH_Environment_GetUserDesktopDir(char **result)](#oh_environment_getuserdesktopdir) | Obtains the sandbox path of the **Desktop** root directory. |
| [FileManagement_ErrCode OH_Environment_GetUserDocumentDir(char **result)](#oh_environment_getuserdocumentdir) | Obtains the sandbox path of the **Document** root directory. |

#### Function Description

#### OH_Environment_GetUserDownloadDir()

```
FileManagement_ErrCode OH_Environment_GetUserDownloadDir(char **result)
```

**Description**

Obtains the sandbox path of the **Download** root directory.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char **result | Double pointer to the path of the **Download** root directory. You also need to include **malloc.h** and use **free()** to release the memory allocated. |

**Returns**

| Type | Description |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | Returns the FileManagement module error code [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode). ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |

#### OH_Environment_GetUserDesktopDir()

```
FileManagement_ErrCode OH_Environment_GetUserDesktopDir(char **result)
```

**Description**

Obtains the sandbox path of the **Desktop** root directory.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char **result | Double pointer to the path of the **Desktop** root directory. You also need to include **malloc.h** and use **free()** to release the memory allocated. |

**Returns**

| Type | Description |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | Returns the FileManagement module error code [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode). ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |

#### OH_Environment_GetUserDocumentDir()

```
FileManagement_ErrCode OH_Environment_GetUserDocumentDir(char **result)
```

**Description**

Obtains the sandbox path of the **Document** root directory.

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| char **result | Double pointer to the path of the **Document** root directory. You also need to include **malloc.h** and use **free()** to release the memory allocated. |

**Returns**

| Type | Description |
| --- | --- |
| [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode) | Returns the FileManagement module error code [FileManagement_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-error-code-h#filemanagement_errcode). ERR_INVALID_PARAMETER 401 - Invalid input parameter, pointer is null. ERR_DEVICE_NOT_SUPPORTED 801 - Device not supported. ERR_ENOMEM 13900011 - Failed to apply for memory. |
