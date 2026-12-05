---
title: "filemanager_service.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h
fileName: capi-filemanager-service-h
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > File Manager Service Kit（文件管理服务） > C API > 头文件和结构体 > 头文件"
updated: "2026-11-30 07:17:14"
---
# filemanager_service.h

#### 概述

声明文件管理服务的数据结构和函数。

**库：** libfilemanager_service_ndk.z.so

**起始版本：** 26.0.1

**相关模块：** [FileManagerService](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanagerservice)

#### 汇总

#### 结构体

| 名称 | 描述 |
| --- | --- |
| [HMS_FileManagerService_SidebarFolder](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanagerservice-hms-sidebarfolder) | 侧边栏文件夹数据结构。 |

#### 枚举

| 名称 | typedef关键字 | 描述 |
| --- | --- | --- |
| [HMS_FileManagerService_ErrCode](#hms_filemanagerservice_errcode) | HMS_FileManagerService_ErrCode | 定义文件管理服务错误码。 |
| [HMS_FileManagerService_SupportFolderType](#hms_filemanagerservice_supportfoldertype) | HMS_FileManagerService_SupportFolderType | 支持的文件夹类型枚举值。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_AddToSidebar(HMS_FileManagerService_SupportFolderType folderType, const HMS_FileManagerService_SidebarFolder *sidebarFolder)](#hms_filemanagerservice_addtosidebar) | 将文件夹添加到侧边栏。 |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_RemoveFromSidebar(HMS_FileManagerService_SupportFolderType folderType, const char *uri)](#hms_filemanagerservice_removefromsidebar) | 从侧边栏删除文件夹。 |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_SetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri, const char *iconResId)](#hms_filemanagerservice_setfoldericon) | 设置文件夹图标。 |
| [HMS_FileManagerService_ErrCode HMS_FileManagerService_UnSetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri)](#hms_filemanagerservice_unsetfoldericon) | 取消设置文件夹图标。 |

#### 枚举类型说明

#### HMS_FileManagerService_ErrCode

```
enum HMS_FileManagerService_ErrCode
```

**描述：**

定义文件管理服务错误码。

**起始版本：** 26.0.1

| 枚举项 | 描述 |
| --- | --- |
| HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS = 0 | 执行成功。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED = 201 | 权限校验失败，应用无权限使用该API，需要申请权限。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_PARAM_ERROR = 401 | 参数错误。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR = 1014000004 | 服务错误。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER = 1014015024 | 文件夹非云盘同步文件夹。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH = 1014015026 | 不允许操作其它应用添加的内容。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST = 1014015027 | URI不存在。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_ALREADY_EXIST = 1014015028 | 侧边栏文件夹已存在。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_NOT_EXIST = 1014015029 | URI未位于侧边栏中。 |
| HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_ROOT = 1014015030 | URI不是云盘同步根。 |

#### HMS_FileManagerService_SupportFolderType

```
enum HMS_FileManagerService_SupportFolderType
```

**描述：**

支持的文件夹类型枚举值。

**起始版本：** 26.0.1

| 枚举项 | 描述 |
| --- | --- |
| HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD = 0 | 云文件夹。 |

#### 函数说明

#### HMS_FileManagerService_AddToSidebar()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_AddToSidebar(HMS_FileManagerService_SupportFolderType folderType, const HMS_FileManagerService_SidebarFolder *sidebarFolder)
```

**描述：**

将文件夹添加到侧边栏。

**需要权限：** ohos.permission.SYNC_ROOT_MANAGER

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | 文件夹类型。 |
| [const HMS_FileManagerService_SidebarFolder](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanagerservice-hms-sidebarfolder) *sidebarFolder | 要添加的侧边栏文件夹。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | 操作结果码。 [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 -执行成功。 [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 -权限校验失败，应用无权限使用该API，需要申请权限。 [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 -服务错误。 [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_ROOT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015030 -URI不是云盘同步根。 [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 -不允许操作其它应用添加的内容。 [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 -URI不存在。 [HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_ALREADY_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015028 -侧边栏文件夹已存在。 |

#### HMS_FileManagerService_RemoveFromSidebar()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_RemoveFromSidebar(HMS_FileManagerService_SupportFolderType folderType, const char *uri)
```

**描述：**

从侧边栏删除文件夹。

**需要权限：** ohos.permission.SYNC_ROOT_MANAGER

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | 文件夹类型。 |
| const char *uri | 要删除的侧边栏文件夹的URI。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | 操作结果码。 [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 -执行成功。 [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 -权限校验失败，应用无权限使用该API，需要申请权限。 [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 -服务错误。 [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_ROOT](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015030 -URI不是云盘同步根。 [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 -不允许操作其它应用添加的内容。 [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 -URI不存在。 [HMS_FILEMANAGERSERVICE_ERRCODE_SIDEBAR_FOLDER_NOT_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015029 -URI未位于侧边栏中。 |

#### HMS_FileManagerService_SetFolderIcon()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_SetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri, const char *iconResId)
```

**描述：**

设置文件夹图标。

**需要权限：** ohos.permission.SYNC_ROOT_MANAGER

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | 文件夹类型。 |
| const char *uri | 需要设置图标的文件夹的URI。 |
| const char *iconResId | 图标资源ID。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | 操作结果码。 [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 -执行成功。 [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 -权限校验失败，应用无权限使用该API，需要申请权限。 [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 -服务错误。 [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 -文件夹非云盘同步文件夹。 [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 -不允许操作其它应用添加的内容。 [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 -URI不存在。 |

#### HMS_FileManagerService_UnSetFolderIcon()

```
HMS_FileManagerService_ErrCode HMS_FileManagerService_UnSetFolderIcon(HMS_FileManagerService_SupportFolderType folderType, const char *uri)
```

**描述：**

取消设置文件夹图标。

**需要权限：** ohos.permission.SYNC_ROOT_MANAGER

**起始版本：** 26.0.1

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [HMS_FileManagerService_SupportFolderType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_supportfoldertype) folderType | 文件夹类型。 |
| const char *uri | 需要取消设置图标的文件夹的URI。 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| [HMS_FileManagerService_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) | 操作结果码。 [HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 0 -执行成功。 [HMS_FILEMANAGERSERVICE_ERRCODE_PERMISSION_DENIED](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 201 -权限校验失败，应用无权限使用该API，需要申请权限。 [HMS_FILEMANAGERSERVICE_ERRCODE_SERVICE_ERROR](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014000004 -服务错误。 [HMS_FILEMANAGERSERVICE_ERRCODE_NOT_SYNC_FOLDER](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015024 -文件夹非云盘同步文件夹。 [HMS_FILEMANAGERSERVICE_ERRCODE_BUNDLE_NAME_MISMATCH](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015026 -不允许操作其它应用添加的内容。 [HMS_FILEMANAGERSERVICE_ERRCODE_URI_NOT_EXIST](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_errcode) 1014015027 -URI不存在。 |
