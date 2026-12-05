---
title: "ModuleInstall"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall
fileName: store-c-moduleinstall
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > AppGallery Kit（应用市场服务） > C API > 模块"
updated: "2026-11-30 07:17:01"
---
# ModuleInstall

#### 概述

描述AppGallery kit提供按需分发能力。

**起始版本：** 5.0.3(15)

#### 汇总

#### 文件

| 名称 | 描述 |
| --- | --- |
| [module_install.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-module_install) | 声明按需分发能力提供的API。 |
| [module_install_v2.h](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/appgallery-c-module_install_v2) | 声明按需分发能力提供的API。 |

#### 类型定义

| 名称 | 描述 |
| --- | --- |
| typedef struct [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) | 安装模块信息。 |
| typedef struct [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) | 安装模块结果。 |
| typedef struct [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) | 模块安装状态回调。 |
| typedef void (*[ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated))(char *bundleName, char *eventInfo) | 监听回调函数。 |
| typedef struct [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) | 安装模块信息。 |
| typedef struct [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) | 安装模块结果。 |
| typedef struct [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) | 模块安装状态回调。 |
| typedef void (*[HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback)) (char *bundleName, char *eventInfo) | 监听回调函数。 |

#### 枚举

| 名称 | 描述 |
| --- | --- |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) { E_NO_ERROR = 0, E_PARAMS = 401, E_QUERY_MODULE = 1006500001, E_REPEATED_CALL = 1006500002, E_CONNECT_SA = 1006500004, E_OFF_WITHOUT_ON = 1006500006, E_CONNECT_SERVICE_EXTENSION = 1006500007, E_WRITE_PARAM = 1006500008, E_REQUEST_SERVER = 1006500009, E_RESPONSE_INVALID = 1006500010, E_INNER_ERROR = 1006500011, E_INTERNAL_COMMUNICATION = 1006500012, E_INVALID_TASK_ID = 1006500013 } | 枚举错误码。 |
| [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated) { INSTALLED = 0, NOT_INSTALLED = 1 } | 枚举安装状态。 |
| [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated) { MODULE_ALREADY_EXISTS = -8, MODULE_UNAVAILABLE = -7, INVALID_REQUEST = -6, NETWORK_ERROR = -5, INVOKER_VERIFICATION_FAILED = -4, FOREGROUND_REQUIRED = -3, ACTIVE_SESSION_LIMIT_EXCEEDED = -2, FAILURE = -1, SUCCESS = 0, DOWNLOAD_WAIT_WIFI = 1 } | 枚举请求码。 |
| [ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated) { CREATE_TASK_FAILED = -4, HIGHER_VERSION_INSTALLED = -3, TASK_ALREADY_EXISTS = -2, TASK_UNFOUND = -1, TASK_CREATED = 0, DOWNLOADING = 1, DOWNLOAD_PAUSED = 2, DOWNLOAD_WAITING = 3, DOWNLOAD_SUCCESSFUL = 4, DOWNLOAD_FAILED = 5, DOWNLOAD_WAIT_FOR_WIFI = 6, INSTALL_WAITING = 20, INSTALLING = 21, INSTALL_SUCCESSFUL = 22, INSTALL_FAILED = 23 } | 枚举任务状态。 |
| typedef enum [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) { HMS_MODULEINSTALL_NO_ERROR = 0, HMS_MODULEINSTALL_PARAM_INVALID = 401, HMS_MODULEINSTALL_QUERY_MODULE_FAILED = 1006500001, HMS_MODULEINSTALL_REPEATED_CALL = 1006500002, HMS_MODULEINSTALL_CONNECT_SA_FAILED= 1006500004, HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED = 1006500006, HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED = 1006500007, HMS_MODULEINSTALL_WRITE_PARAM_FAILED = 1006500008, HMS_MODULEINSTALL_REQUEST_SERVER_FAILED = 1006500009, HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED = 1006500010, HMS_MODULEINSTALL_INNER_ERROR = 1006500011, HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED= 1006500012, HMS_MODULEINSTALL_TASK_ID_INVALID = 1006500013 } | 枚举错误码。 |
| typedef enum [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus) { HMS_MODULEINSTALL_STATUS_INSTALLED = 0, HMS_MODULEINSTALL_STATUS_NOT_INSTALLED = 1 } | 枚举安装状态。 |
| typedef enum [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode) { HMS_MODULEINSTALL_CODE_MODULE_ALREADY_EXISTS = -8, HMS_MODULEINSTALL_CODE_MODULE_UNAVAILABLE = -7, HMS_MODULEINSTALL_CODE_INVALID_REQUEST = -6, HMS_MODULEINSTALL_CODE_NETWORK_ERROR = -5, HMS_MODULEINSTALL_CODE_INVALID_INVOKER = -4, HMS_MODULEINSTALL_CODE_FOREGROUND_REQUIRED = -3, HMS_MODULEINSTALL_CODE_ACTIVE_SESSION_LIMIT_EXCEEDED = -2, HMS_MODULEINSTALL_CODE_FAILURE = -1, HMS_MODULEINSTALL_CODE_SUCCESS = 0, HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI = 1 } | 枚举请求码。 |
| typedef enum [HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus) { HMS_MODULEINSTALL_TASK_CREATE_FAILED = -4, HMS_MODULEINSTALL_TASK_HIGHER_VERSION_INSTALLED = -3, HMS_MODULEINSTALL_TASK_ALREADY_EXISTS= -2, HMS_MODULEINSTALL_TASK_UNFOUND = -1, HMS_MODULEINSTALL_TASK_CREATED = 0, HMS_MODULEINSTALL_TASK_DOWNLOADING = 1, HMS_MODULEINSTALL_TASK_DOWNLOAD_PAUSED = 2, HMS_MODULEINSTALL_TASK_DOWNLOAD_WAITING = 3, HMS_MODULEINSTALL_TASK_DOWNLOAD_SUCCESSFUL = 4, HMS_MODULEINSTALL_TASK_DOWNLOAD_FAILED = 5, HMS_MODULEINSTALL_TASK_DOWNLOAD_WAIT_FOR_WIFI = 6, HMS_MODULEINSTALL_TASK_INSTALL_WAITING = 20, HMS_MODULEINSTALL_TASK_INSTALLING = 21, HMS_MODULEINSTALL_TASK_INSTALL_SUCCESSFUL = 22, HMS_MODULEINSTALL_TASK_INSTALL_FAILED = 23 } | 枚举任务状态。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_GetInstalledModule](#hms_moduleinstall_getinstalledmoduledeprecated)(const char *moduleName, unsigned int length, [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) **installedModule) | 查询模块是否安装。 |
| char *[HMS_ModuleInstall_GetInstalledModuleName](#hms_moduleinstall_getinstalledmodulenamedeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块名。 |
| int [HMS_ModuleInstall_GetInstalledModuleType](#hms_moduleinstall_getinstalledmoduletypedeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块类型。 |
| [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated) [HMS_ModuleInstall_GetModuleInstallStatus](#hms_moduleinstall_getmoduleinstallstatusdeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块安装状态。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_FetchModules](#hms_moduleinstall_fetchmodulesdeprecated)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult) | 请求下载模块。 |
| [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated) [HMS_ModuleInstall_GetFetchModulesRequestCode](#hms_moduleinstall_getfetchmodulesrequestcodedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载请求码。 |
| [ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated) [HMS_ModuleInstall_GetFetchModulesTaskStatus](#hms_moduleinstall_getfetchmodulestaskstatusdeprecated)( const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载任务状态。 |
| char *[HMS_ModuleInstall_GetFetchModulesTaskId](#hms_moduleinstall_getfetchmodulestaskiddeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载任务id。 |
| char *[HMS_ModuleInstall_GetFetchModulesDesc](#hms_moduleinstall_getfetchmodulesdescdeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载描述。 |
| char *[HMS_ModuleInstall_GetFetchModules](#hms_moduleinstall_getfetchmodulesdeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载模块名。 |
| int [HMS_ModuleInstall_GetFetchModulesTotalSize](#hms_moduleinstall_getfetchmodulestotalsizedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载总大小。 |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSize](#hms_moduleinstall_getfetchmodulesdownloadedsizedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载已下载大小。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_CancelTask](#hms_moduleinstall_canceltaskdeprecated)(const char *taskId, unsigned int length, unsigned int cancelResult) | 取消下载任务。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_PauseTask](#hms_moduleinstall_pausetaskdeprecated)(const char *taskId) | 暂停下载任务。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_ShowCellularDataConfirmation](#hms_moduleinstall_showcellulardataconfirmationdeprecated)(const char *taskId, unsigned int length, unsigned int showResult) | 展示流量弹窗。 |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *[HMS_ModuleInstall_CreateStatusCallback](#hms_moduleinstall_createstatuscallbackdeprecated)([ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback) | 创建下载进度监听回调。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_On](#hms_moduleinstall_ondeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) **callback) | 下载进度监听。 |
| void [HMS_ModuleInstall_ReleaseStatusCallback](#hms_moduleinstall_releasestatuscallbackdeprecated)([ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *statusCallback) | 释放下载进度监听回调。 |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_Off](#hms_moduleinstall_offdeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex) | 取消下载进度监听。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_GetInstalledModuleV2](#hms_moduleinstall_getinstalledmodulev2)(const char *moduleName, unsigned int length, [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) **installedModule) | 查询模块是否安装。 |
| char *[HMS_ModuleInstall_GetInstalledModuleNameV2](#hms_moduleinstall_getinstalledmodulenamev2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | 获取模块名。 |
| int [HMS_ModuleInstall_GetInstalledModuleTypeV2](#hms_moduleinstall_getinstalledmoduletypev2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | 获取模块类型。 |
| [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus) [HMS_ModuleInstall_GetModuleInstallStatusV2](#hms_moduleinstall_getmoduleinstallstatusv2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | 获取模块安装状态。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_FetchModulesV2](#hms_moduleinstall_fetchmodulesv2)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) **fetchModulesResult) | 请求下载模块。 |
| [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode) [HMS_ModuleInstall_GetFetchModulesRequestCodeV2](#hms_moduleinstall_getfetchmodulesrequestcodev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载请求码。 |
| [HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus) [HMS_ModuleInstall_GetFetchModulesTaskStatusV2](#hms_moduleinstall_getfetchmodulestaskstatusv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载任务状态。 |
| char *[HMS_ModuleInstall_GetFetchModulesTaskIdV2](#hms_moduleinstall_getfetchmodulestaskidv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载任务id。 |
| char *[HMS_ModuleInstall_GetFetchModulesDescV2](#hms_moduleinstall_getfetchmodulesdescv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载描述。 |
| char *[HMS_ModuleInstall_GetFetchModulesV2](#hms_moduleinstall_getfetchmodulesv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载模块名。 |
| int [HMS_ModuleInstall_GetFetchModulesTotalSizeV2](#hms_moduleinstall_getfetchmodulestotalsizev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载总大小。 |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2](#hms_moduleinstall_getfetchmodulesdownloadedsizev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | 获取模块下载已下载大小。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_CancelTaskV2](#hms_moduleinstall_canceltaskv2)(const char *taskId, unsigned int length, unsigned int cancelResult) | 取消下载任务。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_ShowCellularDataConfirmationV2](#hms_moduleinstall_showcellulardataconfirmationv2)(const char *taskId, unsigned int length, unsigned int showResult) | 向用户展示流量提醒弹窗。 |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *[HMS_ModuleInstall_CreateStatusCallbackV2](#hms_moduleinstall_createstatuscallbackv2)([HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback) *onStatusCallback) | 创建下载进度监听回调。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_OnV2](#hms_moduleinstall_onv2)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) **callback) | 下载进度监听。 |
| void [HMS_ModuleInstall_ReleaseStatusCallbackV2](#hms_moduleinstall_releasestatuscallbackv2)([HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *statusCallback) | 释放监听下载进度的回调。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_OffV2](#hms_moduleinstall_offv2)(const char *bundleName, unsigned int length, unsigned int appIndex) | 取消下载进度监听。 |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_PauseTaskV2](#hms_moduleinstall_pausetaskv2)(const char *taskId) | 暂停下载任务。 |

#### 类型定义说明

#### ModuleInstall_InstalledModule(deprecated)

```
typedef struct ModuleInstall_InstalledModule ModuleInstall_InstalledModule
```

**描述**

安装模块信息。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_InstalledModule

#### ModuleInstall_FetchModulesResult(deprecated)

```
typedef struct ModuleInstall_FetchModulesResult ModuleInstall_FetchModulesResult
```

**描述**

安装模块结果。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_FetchModulesResult

#### ModuleInstall_StatusCallback(deprecated)

```
typedef struct ModuleInstall_StatusCallback ModuleInstall_StatusCallback
```

**描述**

模块安装状态回调。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_StatusCallback

#### ModuleInstall_OnStatusCallback(deprecated)

```
typedef void (*ModuleInstall_OnStatusCallback)(char *bundleName, char *eventInfo)
```

**描述**

监听回调函数。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_OnStatusCallback

**参数：**

| 参数 | 描述 |
| --- | --- |
| char *bundleName | 应用包名。 |
| char *eventInfo | 监听回调信息。 |

#### HMS_ModuleInstall_InstalledModule

```
typedef struct HMS_ModuleInstall_InstalledModule HMS_ModuleInstall_InstalledModule
```

**描述**

安装模块信息。

**起始版本：** 26.0.1

#### HMS_ModuleInstall_FetchModulesResult

```
typedef struct HMS_ModuleInstall_FetchModulesResult HMS_ModuleInstall_FetchModulesResult
```

**描述**

安装模块结果。

**起始版本：** 26.0.1

#### HMS_ModuleInstall_StatusCallback

```
typedef struct HMS_ModuleInstall_StatusCallback HMS_ModuleInstall_StatusCallback
```

**描述**

模块安装状态回调。

**起始版本：** 26.0.1

#### HMS_ModuleInstall_OnStatusCallback

```
typedef void (*HMS_ModuleInstall_OnStatusCallback)(char *bundleName, char *eventInfo)
```

**描述**

监听回调函数。

**起始版本：** 26.0.1

**参数：**

| 参数 | 描述 |
| --- | --- |
| char *bundleName | 应用包名。 |
| char *eventInfo | 监听回调信息。 |

#### 枚举类型说明

#### ModuleInstall_ErrCode(deprecated)

```
enum ModuleInstall_ErrCode
```

**描述**

错误码枚举。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_ErrCode

| 枚举值 | 描述 |
| --- | --- |
| E_NO_ERROR = 0 | 成功。 |
| E_PARAMS = 401 | 无效的参数。 |
| E_QUERY_MODULE = 1006500001 | 调用包管理模块接口异常。 |
| E_REPEATED_CALL = 1006500002 | 重复调用接口，输入相同。 |
| E_CONNECT_SA = 1006500004 | 服务异常。 |
| E_OFF_WITHOUT_ON = 1006500006 | 未与[HMS_ModuleInstall_On](#hms_moduleinstall_ondeprecated)接口共同使用。 |
| E_CONNECT_SERVICE_EXTENSION = 1006500007 | 服务连接失败。 |
| E_WRITE_PARAM = 1006500008 | 参数写入异常。 |
| E_REQUEST_SERVER = 1006500009 | 请求服务异常。 |
| E_RESPONSE_INVALID = 1006500010 | 响应参数无法解析。 |
| E_INNER_ERROR = 1006500011 | 内部错误。 |
| E_INTERNAL_COMMUNICATION = 1006500012 | 内部通信异常。 **起始版本：** 26.0.0 |
| E_INVALID_TASK_ID = 1006500013 | 无效的任务id。 **起始版本：** 26.0.0 |

#### ModuleInstall_InstallStatus(deprecated)

```
enum ModuleInstall_InstallStatus
```

**描述**

安装状态枚举。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_InstallStatus

| 枚举值 | 描述 |
| --- | --- |
| INSTALLED = 0 | 已安装。 |
| NOT_INSTALLED = 1 | 未安装。 |

#### ModuleInstall_RequestCode(deprecated)

```
enum ModuleInstall_RequestCode
```

**描述**

按需下载模块请求码枚举。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_RequestCode

| 枚举值 | 描述 |
| --- | --- |
| MODULE_ALREADY_EXISTS = -8 | 模块已存在。 |
| MODULE_UNAVAILABLE = -7 | 要下载的模块不存在或者模块不适配该设备。 |
| INVALID_REQUEST = -6 | 该请求无效，请求中包含的信息不准确。 |
| NETWORK_ERROR = -5 | 网络异常，请求失败。 |
| INVOKER_VERIFICATION_FAILED = -4 | 调用者信息异常。 |
| FOREGROUND_REQUIRED = -3 | 仅允许应用在前台时请求按需加载。 |
| ACTIVE_SESSION_LIMIT_EXCEEDED = -2 | 请求被拒绝，因为当前至少有一个请求正在下载。 |
| FAILURE = -1 | 失败。 |
| SUCCESS = 0 | 成功。 |
| DOWNLOAD_WAIT_WIFI = 1 | 当前使用的是流量，开发者需要调用 [HMS_ModuleInstall_ShowCellularDataConfirmation](#hms_moduleinstall_showcellulardataconfirmationdeprecated)接口，提醒用户确认是否使用流量下载。 |

#### ModuleInstall_TaskStatus(deprecated)

```
enum ModuleInstall_TaskStatus
```

**描述**

任务状态枚举。

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_TaskStatus

| 枚举值 | 描述 |
| --- | --- |
| CREATE_TASK_FAILED = -4 | 创建下载任务失败。 |
| HIGHER_VERSION_INSTALLED = -3 | 本地存在相同或者更高版本。 |
| TASK_ALREADY_EXISTS = -2 | 下载任务已存在。 |
| TASK_UNFOUND = -1 | 下载任务不存在。 |
| TASK_CREATED = 0 | 创建下载任务成功。 |
| DOWNLOADING = 1 | 下载中。 |
| DOWNLOAD_PAUSED = 2 | 暂停中。 |
| DOWNLOAD_WAITING = 3 | 等待下载中。 |
| DOWNLOAD_SUCCESSFUL = 4 | 下载成功。 |
| DOWNLOAD_FAILED = 5 | 下载失败。 |
| DOWNLOAD_WAIT_FOR_WIFI = 6 | Wi-Fi预约。 |
| INSTALL_WAITING = 20 | 等待安装。 |
| INSTALLING = 21 | 安装中。 |
| INSTALL_SUCCESSFUL = 22 | 安装完成。 |
| INSTALL_FAILED = 23 | 安装失败。 |

#### HMS_ModuleInstall_ErrCode

```
enum HMS_ModuleInstall_ErrCode
```

**描述**

错误码枚举。

**起始版本：** 26.0.1

| 枚举值 | 描述 |
| --- | --- |
| HMS_MODULEINSTALL_NO_ERROR = 0 | 成功。 |
| HMS_MODULEINSTALL_PARAM_INVALID = 401 | 无效的参数。 |
| HMS_MODULEINSTALL_QUERY_MODULE_FAILED = 1006500001 | 调用包管理模块接口异常。 |
| HMS_MODULEINSTALL_REPEATED_CALL = 1006500002 | 重复调用接口，输入相同。 |
| HMS_MODULEINSTALL_CONNECT_SA_FAILED = 1006500004 | 服务异常。 |
| HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED = 1006500006 | 未与[HMS_ModuleInstall_OnV2](#hms_moduleinstall_onv2)接口共同使用。 |
| HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED = 1006500007 | 服务连接失败。 |
| HMS_MODULEINSTALL_WRITE_PARAM_FAILED = 1006500008 | 参数写入异常。 |
| HMS_MODULEINSTALL_REQUEST_SERVER_FAILED = 1006500009 | 请求服务异常。 |
| HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED = 1006500010 | 响应参数无法解析。 |
| HMS_MODULEINSTALL_INNER_ERROR = 1006500011 | 内部异常。 |
| HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED = 1006500012 | 内部通信异常。 |
| HMS_MODULEINSTALL_TASK_ID_INVALID = 1006500013 | 无效的任务id。 |

#### HMS_ModuleInstall_InstallStatus

```
enum HMS_ModuleInstall_InstallStatus
```

**描述**

安装状态枚举。

**起始版本：** 26.0.1

| 枚举值 | 描述 |
| --- | --- |
| HMS_MODULEINSTALL_STATUS_INSTALLED = 0 | 已安装。 |
| HMS_MODULEINSTALL_STATUS_NOT_INSTALLED = 1 | 未安装。 |

#### HMS_ModuleInstall_RequestCode

```
enum HMS_ModuleInstall_RequestCode
```

**描述**

按需下载模块请求码枚举。

**起始版本：** 26.0.1

| 枚举值 | 描述 |
| --- | --- |
| HMS_MODULEINSTALL_CODE_MODULE_ALREADY_EXISTS = -8 | 模块已存在。 |
| HMS_MODULEINSTALL_CODE_MODULE_UNAVAILABLE = -7 | 要下载的模块不存在或者模块不适配该设备。 |
| HMS_MODULEINSTALL_CODE_INVALID_REQUEST = -6 | 该请求无效，请求中包含的信息不准确。 |
| HMS_MODULEINSTALL_CODE_NETWORK_ERROR = -5 | 网络异常，请求失败。 |
| HMS_MODULEINSTALL_CODE_INVALID_INVOKER = -4 | 调用者信息异常。 |
| HMS_MODULEINSTALL_CODE_FOREGROUND_REQUIRED = -3 | 仅允许应用在前台时请求按需加载。 |
| HMS_MODULEINSTALL_CODE_ACTIVE_SESSION_LIMIT_EXCEEDED = -2 | 请求被拒绝，因为当前至少有一个请求正在下载。 |
| HMS_MODULEINSTALL_CODE_FAILURE = -1 | 失败。 |
| HMS_MODULEINSTALL_CODE_SUCCESS = 0 | 成功。 |
| HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI = 1 | 当前使用的是流量，开发者需要调用[HMS_ModuleInstall_ShowCellularDataConfirmationV2](#hms_moduleinstall_showcellulardataconfirmationv2)接口，提醒用户确认是否使用流量下载。 |

#### HMS_ModuleInstall_TaskStatus

```
enum HMS_ModuleInstall_TaskStatus
```

**描述**

任务状态枚举。

**起始版本：** 26.0.1

| 枚举值 | 描述 |
| --- | --- |
| HMS_MODULEINSTALL_TASK_CREATE_FAILED = -4 | 创建下载任务失败。 |
| HMS_MODULEINSTALL_TASK_HIGHER_VERSION_INSTALLED = -3 | 本地存在相同或者更高版本。 |
| HMS_MODULEINSTALL_TASK_ALREADY_EXISTS = -2 | 本地存在相同或者更高版本。 |
| HMS_MODULEINSTALL_TASK_UNFOUND = -1 | 下载任务不存在。 |
| HMS_MODULEINSTALL_TASK_CREATED = 0 | 创建下载任务成功。 |
| HMS_MODULEINSTALL_TASK_DOWNLOADING = 1 | 下载中。 |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_PAUSED = 2 | 暂停中。 |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_WAITING = 3 | 等待下载中。 |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_SUCCESSFUL = 4 | 下载成功。 |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_FAILED = 5 | 下载失败。 |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_WAIT_FOR_WIFI = 6 | Wi-Fi预约。 |
| HMS_MODULEINSTALL_TASK_INSTALL_WAITING = 20 | 等待安装。 |
| HMS_MODULEINSTALL_TASK_INSTALLING = 21 | 安装中。 |
| HMS_MODULEINSTALL_TASK_INSTALL_SUCCESSFUL = 22 | 安装完成。 |
| HMS_MODULEINSTALL_TASK_INSTALL_FAILED = 23 | 安装失败。 |

#### 函数说明

#### HMS_ModuleInstall_GetInstalledModule(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_GetInstalledModule(const char *moduleName, unsigned int length,
    ModuleInstall_InstalledModule **installedModule)
```

**描述**

查询模块是否安装。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetInstalledModuleV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *moduleName | 模块名。 |
| unsigned int length | 模块名长度，最大长度512。 |
| [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) **installedModule | 模块信息。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_QUERY_MODULE表示调用包管理模块接口异常。

#### HMS_ModuleInstall_GetInstalledModuleName(deprecated)

```
char *HMS_ModuleInstall_GetInstalledModuleName(const ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块名。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetInstalledModuleNameV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | 模块信息。 |

**返回：**

返回模块名。

#### HMS_ModuleInstall_GetInstalledModuleType(deprecated)

```
int HMS_ModuleInstall_GetInstalledModuleType(const ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块类型。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetInstalledModuleTypeV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | 模块信息。 |

**返回：**

返回模块类型, 取值参考：[bundleManager.ModuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager#moduletype)。当[ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated)=1时，默认返回0。

#### HMS_ModuleInstall_GetModuleInstallStatus(deprecated)

```
ModuleInstall_InstallStatus HMS_ModuleInstall_GetModuleInstallStatus(const ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块安装状态。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetModuleInstallStatusV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | 模块信息。 |

**返回：**

模块安装状态，取值参考：[ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated)。

#### HMS_ModuleInstall_FetchModules(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_FetchModules(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, ModuleInstall_FetchModulesResult **fetchModulesResult)
```

**描述**

请求下载模块。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_FetchModulesV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| char **moduleNames | 模块名数组。 |
| unsigned int moduleNamesLength | 模块名数组长度，最大长度512。 |
| [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult | 模块安装结果。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_CONNECT_SA表示服务异常；返回E_CONNECT_SERVICE_EXTENSION表示服务连接失败；返回E_WRITE_PARAM表示参数写入异常；返回E_REQUEST_SERVER表示请求服务异常；返回E_RESPONSE_INVALID表示响应参数无法解析；返回E_INNER_ERROR表示内部错误。

#### HMS_ModuleInstall_GetFetchModulesRequestCode(deprecated)

```
ModuleInstall_RequestCode HMS_ModuleInstall_GetFetchModulesRequestCode(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载请求码。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesRequestCodeV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

按需下载模块请求码，取值参考: [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated)。

#### HMS_ModuleInstall_GetFetchModulesTaskStatus(deprecated)

```
ModuleInstall_TaskStatus HMS_ModuleInstall_GetFetchModulesTaskStatus(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载任务状态。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesTaskStatusV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

模块下载任务状态，取值参考：[ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated)。

#### HMS_ModuleInstall_GetFetchModulesTaskId(deprecated)

```
char *HMS_ModuleInstall_GetFetchModulesTaskId(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载任务id。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesTaskIdV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

任务id。

#### HMS_ModuleInstall_GetFetchModulesDesc(deprecated)

```
char *HMS_ModuleInstall_GetFetchModulesDesc(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载描述。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesDescV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

下载描述。

#### HMS_ModuleInstall_GetFetchModules(deprecated)

```
char* HMS_ModuleInstall_GetFetchModules(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载模块名。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

下载模块名。

#### HMS_ModuleInstall_GetFetchModulesTotalSize(deprecated)

```
int HMS_ModuleInstall_GetFetchModulesTotalSize(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载总大小。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesTotalSizeV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

下载模块总大小，单位是Byte。

#### HMS_ModuleInstall_GetFetchModulesDownloadedSize(deprecated)

```
int HMS_ModuleInstall_GetFetchModulesDownloadedSize(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载已下载大小。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | 模块安装结果。 |

**返回：**

已下载模块大小。

#### HMS_ModuleInstall_CancelTask(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_CancelTask(const char *taskId, unsigned int length, unsigned int cancelResult)
```

**描述**

取消下载任务。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_CancelTaskV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |
| unsigned int length | 任务id长度，最大长度512。 |
| unsigned int cancelResult | 取消下载结果。 0：成功。 1：失败。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_CONNECT_SERVICE_EXTENSION表示服务连接失败；返回E_WRITE_PARAM表示参数写入异常；返回E_REQUEST_SERVER表示请求服务异常；返回E_RESPONSE_INVALID表示响应参数无法解析。

#### HMS_ModuleInstall_PauseTask(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_PauseTask(const char *taskId)
```

**描述**

暂停下载任务。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.0

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_PauseTaskV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_INVALID_TASK_ID表示无效的任务id；返回E_INTERNAL_COMMUNICATION表示内部通信异常。

#### HMS_ModuleInstall_ShowCellularDataConfirmation(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_ShowCellularDataConfirmation(const char *taskId, unsigned int length, unsigned int showResult)
```

**描述**

展示流量弹窗。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_ShowCellularDataConfirmationV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |
| unsigned int length | 任务id长度，最大长度512。 |
| unsigned int showResult | 展示流量弹窗结果。 0：成功。 1：失败。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_CONNECT_SERVICE_EXTENSION表示服务连接失败；返回E_WRITE_PARAM表示参数写入异常；返回E_REQUEST_SERVER表示请求服务异常；返回E_RESPONSE_INVALID表示响应参数无法解析。

#### HMS_ModuleInstall_CreateStatusCallback(deprecated)

```
ModuleInstall_StatusCallback *HMS_ModuleInstall_CreateStatusCallback(ModuleInstall_OnStatusCallback *onStatusCallback)
```

**描述**

创建下载进度监听回调。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_CreateStatusCallbackV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| [ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback | 下载进度监听回调函数。 |

**返回：**

下载进度监听回调。

#### HMS_ModuleInstall_On(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_On(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, ModuleInstall_StatusCallback **callback)
```

**描述**

下载进度监听。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_OnV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| unsigned int appIndex | 应用分身索引。 |
| unsigned int period | 监听周期。 |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) **callback | 下载进度监听回调。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_REPEATED_CALL表示重复调用接口；返回E_CONNECT_SA表示服务异常。

#### HMS_ModuleInstall_ReleaseStatusCallback(deprecated)

```
void HMS_ModuleInstall_ReleaseStatusCallback(ModuleInstall_StatusCallback *statusCallback)
```

**描述**

释放下载进度监听回调。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_ReleaseStatusCallbackV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *statusCallback | 下载进度监听回调。 |

#### HMS_ModuleInstall_Off(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_Off(const char *bundleName, unsigned int length, unsigned int appIndex)
```

**描述**

取消下载进度监听。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**废弃版本：** 26.0.1

**替代接口：** HMS_ModuleInstall_OffV2

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| unsigned int appIndex | 应用分身索引。 |

**返回：**

返回E_NO_ERROR表示成功；返回E_PARAMS表示输入参数错误；返回E_OFF_WITHOUT_ON表示未与监听接口共同使用；返回E_CONNECT_SA表示服务异常。

#### HMS_ModuleInstall_GetInstalledModuleV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_GetInstalledModuleV2(const char *moduleName, unsigned int length,
    HMS_ModuleInstall_InstalledModule **installedModule)
```

**描述**

查询模块是否安装。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *moduleName | 模块名。 |
| unsigned int length | 模块名长度，最大长度512。 |
| [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) **installedModule | 模块信息。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_QUERY_MODULE_FAILED表示调用包管理模块接口异常。

#### HMS_ModuleInstall_GetInstalledModuleNameV2

```
char *HMS_ModuleInstall_GetInstalledModuleNameV2(const HMS_ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块名。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | 模块信息。 |

**返回：**

返回模块名。

#### HMS_ModuleInstall_GetInstalledModuleTypeV2

```
int HMS_ModuleInstall_GetInstalledModuleTypeV2(const HMS_ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块类型。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | 模块信息。 |

**返回：**

返回模块类型, 取值参考：[bundleManager.ModuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-bundlemanager#moduletype)。当[HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus)=1时，默认返回0。

#### HMS_ModuleInstall_GetModuleInstallStatusV2

```
HMS_ModuleInstall_InstallStatus HMS_ModuleInstall_GetModuleInstallStatusV2(
    const HMS_ModuleInstall_InstalledModule *installedModule)
```

**描述**

获取模块安装状态。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | 模块信息。 |

**返回：**

模块安装状态，取值参考：[HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus)。

#### HMS_ModuleInstall_FetchModulesV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_FetchModulesV2(const char *bundleName, unsigned int length,
    char **moduleNames, unsigned int moduleNamesLength, HMS_ModuleInstall_FetchModulesResult **fetchModulesResult)
```

**描述**

请求下载模块。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| char **moduleNames | 模块名数组。 |
| unsigned int moduleNamesLength | 模块名数组长度，最大长度512。 |
| [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) **fetchModulesResult | 模块安装结果。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_CONNECT_SA_FAILED表示服务异常；返回HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED表示服务连接失败；返回HMS_MODULEINSTALL_WRITE_PARAM_FAILED表示参数写入异常；返回HMS_MODULEINSTALL_REQUEST_SERVER_FAILED表示请求服务异常；返回HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED表示响应参数无法解析；返回HMS_MODULEINSTALL_INNER_ERROR表示内部错误。

#### HMS_ModuleInstall_GetFetchModulesRequestCodeV2

```
HMS_ModuleInstall_RequestCode HMS_ModuleInstall_GetFetchModulesRequestCodeV2(
    const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载请求码。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

按需下载模块请求码，取值参考: [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode)。

#### HMS_ModuleInstall_GetFetchModulesTaskStatusV2

```
HMS_ModuleInstall_TaskStatus HMS_ModuleInstall_GetFetchModulesTaskStatusV2(
    const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载任务状态。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

模块下载任务状态，取值参考：[HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus)。

#### HMS_ModuleInstall_GetFetchModulesTaskIdV2

```
char *HMS_ModuleInstall_GetFetchModulesTaskIdV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载任务id。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

任务id。

#### HMS_ModuleInstall_GetFetchModulesDescV2

```
char *HMS_ModuleInstall_GetFetchModulesDescV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载描述。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

模块下载结果描述。

#### HMS_ModuleInstall_GetFetchModulesV2

```
char *HMS_ModuleInstall_GetFetchModulesV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载模块名。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

下载模块名。

#### HMS_ModuleInstall_GetFetchModulesTotalSizeV2

```
int HMS_ModuleInstall_GetFetchModulesTotalSizeV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载总大小。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

下载模块总大小，单位是Byte。

#### HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2

```
int HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**描述**

获取模块下载已下载大小。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | 模块安装结果。 |

**返回：**

已下载模块大小。

#### HMS_ModuleInstall_CancelTaskV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_CancelTaskV2(const char *taskId, unsigned int length,
    unsigned int cancelResult)
```

**描述**

取消下载任务。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |
| unsigned int length | 任务id长度，最大长度512。 |
| unsigned int cancelResult | 取消下载结果。 0：成功。 1：失败。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED表示服务连接失败；返回HMS_MODULEINSTALL_WRITE_PARAM_FAILED表示参数写入异常；返回HMS_MODULEINSTALL_REQUEST_SERVER_FAILED表示请求服务异常；返回HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED表示响应参数无法解析。

#### HMS_ModuleInstall_PauseTaskV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_PauseTaskV2(const char *taskId)
```

**描述**

暂停下载任务。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_TASK_ID_INVALID表示无效的任务id；返回HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED表示内部通信异常。

#### HMS_ModuleInstall_ShowCellularDataConfirmationV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_ShowCellularDataConfirmationV2(const char *taskId, unsigned int length,
    unsigned int showResult)
```

**描述**

向用户展示流量提醒弹窗。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *taskId | 任务id。 |
| unsigned int length | 任务id长度，最大长度512。 |
| unsigned int showResult | 展示流量弹窗结果。 0：成功。 1：失败。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED表示服务连接失败；返回HMS_MODULEINSTALL_WRITE_PARAM_FAILED表示参数写入异常；返回HMS_MODULEINSTALL_REQUEST_SERVER_FAILED表示请求服务异常；返回HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED表示响应参数无法解析。

#### HMS_ModuleInstall_CreateStatusCallbackV2

```
HMS_ModuleInstall_StatusCallback *HMS_ModuleInstall_CreateStatusCallbackV2(
    HMS_ModuleInstall_OnStatusCallback *onStatusCallback)
```

**描述**

创建下载进度监听回调。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| [HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback) *onStatusCallback | 下载进度监听回调函数。 |

**返回：**

下载进度监听回调。

#### HMS_ModuleInstall_OnV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_OnV2(const char *bundleName, unsigned int length, unsigned int appIndex,
    unsigned int period, HMS_ModuleInstall_StatusCallback **callback)
```

**描述**

下载进度监听。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| unsigned int appIndex | 应用分身索引。 |
| unsigned int period | 监听周期。 |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) **callback | 下载进度监听回调。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_REPEATED_CALL表示重复调用接口；返回HMS_MODULEINSTALL_CONNECT_SA_FAILED表示服务异常。

#### HMS_ModuleInstall_ReleaseStatusCallbackV2

```
void HMS_ModuleInstall_ReleaseStatusCallbackV2(HMS_ModuleInstall_StatusCallback *statusCallback)
```

**描述**

释放下载进度监听回调。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *statusCallback | 下载进度监听回调。 |

#### HMS_ModuleInstall_OffV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_OffV2(const char *bundleName, unsigned int length, unsigned int appIndex)
```

**描述**

取消下载进度监听。

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 26.0.1

**参数：**

| 名称 | 描述 |
| --- | --- |
| const char *bundleName | 包名。 |
| unsigned int length | 包名长度，最大长度512。 |
| unsigned int appIndex | 应用分身索引。 |

**返回：**

返回HMS_MODULEINSTALL_NO_ERROR表示成功；返回HMS_MODULEINSTALL_PARAM_INVALID表示输入参数错误；返回HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED表示未与监听接口共同使用；返回HMS_MODULEINSTALL_CONNECT_SA_FAILED表示服务异常。
