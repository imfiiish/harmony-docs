---
title: "module_install.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-module_install
fileName: store-c-module_install
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > AppGallery Kit（应用市场服务） > C API > 头文件"
updated: "2026-11-30 07:17:01"
---
# module_install.h

#### 概述

声明按需分发能力的API。

**引用文件：** <AppGalleryKit/module_install.h>

**库：** libhmsmoduleinstall.so

**系统能力：** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**起始版本：** 5.0.3(15)

**相关模块：** [ModuleInstall](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall)

**废弃版本：** 26.0.1

**替代引用文件：** <AppGalleryKit/module_install_v2.h>

#### 汇总

#### 类型

| 名称 | 描述 |
| --- | --- |
| typedef struct [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) | 安装模块信息。 |
| typedef struct [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) | 安装模块结果。 |
| typedef struct [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) | 模块安装状态回调。 |
| typedef void [ModuleInstall_OnStatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_onstatuscallbackdeprecated) | 监听回调函数。 |

#### 枚举

| 名称 | 描述 |
| --- | --- |
| typedef enum [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) { E_NO_ERROR = 0, E_PARAMS = 401, E_QUERY_MODULE = 1006500001, E_REPEATED_CALL = 1006500002, E_CONNECT_SA = 1006500004, E_OFF_WITHOUT_ON = 1006500006, E_CONNECT_SERVICE_EXTENSION = 1006500007, E_WRITE_PARAM = 1006500008, E_REQUEST_SERVER = 1006500009, E_RESPONSE_INVALID = 1006500010, E_INNER_ERROR = 1006500011, E_INTERNAL_COMMUNICATION = 1006500012, E_INVALID_TASK_ID = 1006500013 } | 枚举错误码。 |
| typedef enum [ModuleInstall_InstallStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installstatusdeprecated) { INSTALLED = 0, NOT_INSTALLED = 1 } | 枚举安装状态。 |
| typedef enum [ModuleInstall_RequestCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_requestcodedeprecated) { MODULE_ALREADY_EXISTS = -8, MODULE_UNAVAILABLE = -7, INVALID_REQUEST = -6, NETWORK_ERROR = -5, INVOKER_VERIFICATION_FAILED = -4, FOREGROUND_REQUIRED = -3, ACTIVE_SESSION_LIMIT_EXCEEDED = -2, FAILURE = -1, SUCCESS = 0, DOWNLOAD_WAIT_WIFI = 1 } | 枚举请求码。 |
| typedef enum [ModuleInstall_TaskStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_taskstatusdeprecated) { CREATE_TASK_FAILED = -4, HIGHER_VERSION_INSTALLED = -3, TASK_ALREADY_EXISTS = -2, TASK_UNFOUND = -1, TASK_CREATED = 0, DOWNLOADING = 1, DOWNLOAD_PAUSED = 2, DOWNLOAD_WAITING = 3, DOWNLOAD_SUCCESSFUL = 4, DOWNLOAD_FAILED = 5, DOWNLOAD_WAIT_FOR_WIFI = 6, INSTALL_WAITING = 20, INSTALLING = 21, INSTALL_SUCCESSFUL = 22, INSTALL_FAILED = 23 } | 枚举任务状态。 |

#### 函数

| 名称 | 描述 |
| --- | --- |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_GetInstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduledeprecated)(const char *moduleName, unsigned int length, [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) **installedModule) | 查询模块是否安装。 |
| char *[HMS_ModuleInstall_GetInstalledModuleName](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulenamedeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块名。 |
| int [HMS_ModuleInstall_GetInstalledModuleType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduletypedeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块类型。 |
| [ModuleInstall_InstallStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installstatusdeprecated) [HMS_ModuleInstall_GetModuleInstallStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getmoduleinstallstatusdeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | 获取模块安装状态。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_FetchModules](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesdeprecated)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult) | 请求下载模块。 |
| [ModuleInstall_RequestCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_requestcodedeprecated) [HMS_ModuleInstall_GetFetchModulesRequestCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesrequestcodedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载请求码。 |
| [ModuleInstall_TaskStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_taskstatusdeprecated) [HMS_ModuleInstall_GetFetchModulesTaskStatus](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskstatusdeprecated)( const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载任务状态。 |
| char *[HMS_ModuleInstall_GetFetchModulesTaskId](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskiddeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载任务id。 |
| char *[HMS_ModuleInstall_GetFetchModulesDesc](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdescdeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载描述。 |
| char *[HMS_ModuleInstall_GetFetchModules](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载模块名。 |
| int [HMS_ModuleInstall_GetFetchModulesTotalSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestotalsizedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载总大小。 |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdownloadedsizedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | 获取模块下载已下载大小。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_CancelTask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_canceltaskdeprecated)(const char *taskId, unsigned int length, unsigned int cancelResult) | 取消下载任务。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_PauseTask](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_pausetaskdeprecated)(const char *taskId) | 暂停下载任务。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_ShowCellularDataConfirmation](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_showcellulardataconfirmationdeprecated)(const char *taskId, unsigned int length, unsigned int showResult) | 向用户展示流量提醒弹窗。 |
| [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) *[HMS_ModuleInstall_CreateStatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_createstatuscallbackdeprecated)([ModuleInstall_OnStatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback) | 创建下载进度监听回调。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_On](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_ondeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) **callback) | 下载进度监听。 |
| void [HMS_ModuleInstall_ReleaseStatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_releasestatuscallbackdeprecated)([ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) *statusCallback) | 释放下载进度监听回调。 |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_Off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_offdeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex) | 取消下载进度监听。 |
