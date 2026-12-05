---
title: "filemanager_service.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h
fileName: capi-filemanager-service-h
lang: en
section: "Guides and API references > API references > Application Services > File Manager Service Kit > C APIs > Header Files and Structs > Header Files"
updated: "2026-12-02 11:55:17"
---
# filemanager_service.h

#### Overview

Declares the data structures and functions of the file management service.

**Library:** libfilemanager_service_ndk.z.so

**Since:** 26.0.1

**Related module:** [FileManagerService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanagerservice)

#### Summary

#### Structs

| Name | Description |
| --- | --- |
| [HMS_FileManagerService_SidebarFolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanagerservice-hms-sidebarfolder) | Data structure of a sidebar folder. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [HMS_FileManagerService_ErrCode](#hms_filemanagerservice_errcode) | HMS_FileManagerService_ErrCode | Defines the error codes of the file management service. |
| [HMS_FileManagerService_SupportFolderType](#hms_filemanagerservice_supportfoldertype) | HMS_FileManagerService_SupportFolderType | Enumerates the supported folder types. |

#### Functions

| Name | Description |
| --- | --- |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_AddToSidebar(HMS_FileManagerService_SupportFolderType folderType, const HMS_FileManagerService_SidebarFolder *sidebarFolder)](#hms_filemanagerservice_addtosidebar) | Adds a folder to the sidebar. |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_RemoveFromSidebar(HMS_FileManagerService_SupportFolderType folderType, const char *uri)](#hms_filemanagerservice_removefromsidebar) | Removes a folder from the sidebar. |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_SetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri, const char *iconResId)](#hms_filemanagerservice_setfoldericon) | Sets a folder icon. |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_UnSetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri)](#hms_filemanagerservice_unsetfoldericon) | Resets a folder icon. |

#### Enum Description

#### HMS_FileManagerService_ErrCode

```
enum HMS_FileManagerService_ErrCode
```

**Description:**

Defines the error codes of the file management service.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS = 0 | Execution succeeds. |
| HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED = 201 | Permission verification fails. The app does not have the permission to use the API. |
| HMS_FILEMANAGERSERVICE_ERRCODE_PARAM_ERROR = 401 | Parameter error. |
| HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR = 1014000004 | Service error. |
| HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER = 1014015024 | The folder is not a cloud disk synchronization folder. |
| HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH = 1014015026 | Operations on content added by other apps are not allowed. |
| HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST = 1014015027 | The URI does not exist. |
| HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_ALREADY_EXIST = 1014015028 | The sidebar folder already exists. |
| HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_NOT_EXIST = 1014015029 | The URI is not in the sidebar. |

#### HMS_FileManagerService_SupportFolderType

```
enum HMS_FileManagerService_SupportFolderType
```

**Description:**

Enumerates the supported folder types.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD = 0 | Cloud folder. |

#### Function Description

#### HMS_FileManagerService_AddToSidebar()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_AddToSidebar(HMS_FileManagerService_SupportFolderType folderType, const HMS_FileManagerService_SidebarFolder *sidebarFolder)
```

**Description:**

Adds a folder to the sidebar.

**Required permissions:** ohos.permission.SYNC_ROOT_MANAGER

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | Folder type. |
| [const HMS_FileManagerService_SidebarFolder](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanagerservice-hms-sidebarfolder) *sidebarFolder | Sidebar folder to be added. |

**Returns**

| Type | Description |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | Operation result code. [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 - Execution succeeds. [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 - Permission verification fails. The app does not have the permission to use the API. [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 - Service error. [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 - The folder is not a cloud disk synchronization folder. [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 - The URI does not exist. [HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_ALREADY_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015028 - The sidebar folder already exists. |

#### HMS_FileManagerService_RemoveFromSidebar()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_RemoveFromSidebar(HMS_FileManagerService_SupportFolderType folderType, const char *uri)
```

**Description:**

Removes a folder from the sidebar.

**Required permissions:** ohos.permission.SYNC_ROOT_MANAGER

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | Folder type. |
| const char *uri | URI of the sidebar folder to be removed. |

**Returns**

| Type | Description |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | Operation result code. [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 - Execution succeeds. [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 - Permission verification fails. The app does not have the permission to use the API. [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 - Service error. [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 - The folder is not a cloud disk synchronization folder. [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 - Operations on content added by other apps are not allowed. [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 - The URI does not exist. [HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015029 - The URI is not in the sidebar. |

#### HMS_FileManagerService_SetFolderIcon()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_SetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri, const char *iconResId)
```

**Description:**

Sets a folder icon.

**Required permissions:** ohos.permission.SYNC_ROOT_MANAGER

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | Folder type. |
| const char *uri | URI of the folder for which the icon is to be set. |
| const char *iconResId | Icon resource ID. |

**Returns**

| Type | Description |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | Operation result code. [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 - Execution succeeds. [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 - Permission verification fails. The app does not have the permission to use the API. [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 - Service error. [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 - The folder is not a cloud disk synchronization folder. [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 - Operations on content added by other apps are not allowed. [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 - The URI does not exist. |

#### HMS_FileManagerService_UnSetFolderIcon()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_UnSetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri)
```

**Description:**

Resets a folder icon.

**Required permissions:** ohos.permission.SYNC_ROOT_MANAGER

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | Folder type. |
| const char *uri | URI of the folder for which the icon needs to be reset. |

**Returns**

| Type | Description |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | Operation result code. [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 - Execution succeeds. [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 - Permission verification fails. The app does not have the permission to use the API. [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 - Service error. [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 - The folder is not a cloud disk synchronization folder. [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 - Operations on content added by other apps are not allowed. [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 - The URI does not exist. |
