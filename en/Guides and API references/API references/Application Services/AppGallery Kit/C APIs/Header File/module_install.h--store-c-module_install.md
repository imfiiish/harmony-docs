---
title: "module_install.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-module_install
fileName: store-c-module_install
lang: en
section: "Guides and API references > API references > Application Services > AppGallery Kit > C APIs > Header File"
updated: "2026-12-02 11:55:08"
---
# module_install.h

#### Overview

Declares the APIs provided by the on-demand distribution capability.

**Included file:** <AppGalleryKit/module_install.h>

**Library:** libhmsmoduleinstall.so

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Related module:** [ModuleInstall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall)

**Deprecated since:** 26.0.1

**Substitute file:** <AppGalleryKit/module_install_v2.h>

#### Summary

#### Types

| Name | Description |
| --- | --- |
| typedef struct [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) | Module information. |
| typedef struct [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) | Module installation result. |
| typedef struct [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) | Module installation status callback. |
| typedef void [ModuleInstall_OnStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_onstatuscallbackdeprecated) | Listener callback. |

#### Enumerations

| Name | Description |
| --- | --- |
| typedef enum [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) { E_NO_ERROR = 0, E_PARAMS = 401, E_QUERY_MODULE = 1006500001, E_REPEATED_CALL = 1006500002, E_CONNECT_SA = 1006500004, E_OFF_WITHOUT_ON = 1006500006, E_CONNECT_SERVICE_EXTENSION = 1006500007, E_WRITE_PARAM = 1006500008, E_REQUEST_SERVER = 1006500009, E_RESPONSE_INVALID = 1006500010, E_INNER_ERROR = 1006500011, E_INTERNAL_COMMUNICATION = 1006500012, E_INVALID_TASK_ID = 1006500013 } | Enumerates error codes. |
| typedef enum [ModuleInstall_InstallStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installstatusdeprecated) { INSTALLED = 0, NOT_INSTALLED = 1 } | Enumerates installation statuses. |
| typedef enum [ModuleInstall_RequestCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_requestcodedeprecated) { MODULE_ALREADY_EXISTS = -8, MODULE_UNAVAILABLE = -7, INVALID_REQUEST = -6, NETWORK_ERROR = -5, INVOKER_VERIFICATION_FAILED = -4, FOREGROUND_REQUIRED = -3, ACTIVE_SESSION_LIMIT_EXCEEDED = -2, FAILURE = -1, SUCCESS = 0, DOWNLOAD_WAIT_WIFI = 1 } | Enumerates request codes. |
| typedef enum [ModuleInstall_TaskStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_taskstatusdeprecated) { CREATE_TASK_FAILED = -4, HIGHER_VERSION_INSTALLED = -3, TASK_ALREADY_EXISTS = -2, TASK_UNFOUND = -1, TASK_CREATED = 0, DOWNLOADING = 1, DOWNLOAD_PAUSED = 2, DOWNLOAD_WAITING = 3, DOWNLOAD_SUCCESSFUL = 4, DOWNLOAD_FAILED = 5, DOWNLOAD_WAIT_FOR_WIFI = 6, INSTALL_WAITING = 20, INSTALLING = 21, INSTALL_SUCCESSFUL = 22, INSTALL_FAILED = 23 } | Enumerates task statuses. |

#### Functions

| Name | Description |
| --- | --- |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_GetInstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduledeprecated)(const char *moduleName, unsigned int length, [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) **installedModule) | Queries whether a module has been installed. |
| char *[HMS_ModuleInstall_GetInstalledModuleName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulenamedeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module name. |
| int [HMS_ModuleInstall_GetInstalledModuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduletypedeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module type. |
| [ModuleInstall_InstallStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installstatusdeprecated) [HMS_ModuleInstall_GetModuleInstallStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getmoduleinstallstatusdeprecated)(const [ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module installation status. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_FetchModules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesdeprecated)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult) | Requests to download a module. |
| [ModuleInstall_RequestCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_requestcodedeprecated) [HMS_ModuleInstall_GetFetchModulesRequestCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesrequestcodedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download request code. |
| [ModuleInstall_TaskStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_taskstatusdeprecated) [HMS_ModuleInstall_GetFetchModulesTaskStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskstatusdeprecated)( const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download task status. |
| char *[HMS_ModuleInstall_GetFetchModulesTaskId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskiddeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download task ID. |
| char *[HMS_ModuleInstall_GetFetchModulesDesc](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdescdeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download description. |
| char *[HMS_ModuleInstall_GetFetchModules](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the name of the downloaded module. |
| int [HMS_ModuleInstall_GetFetchModulesTotalSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestotalsizedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the total download size of the module. |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdownloadedsizedeprecated)(const [ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the downloaded size of the module. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_CancelTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_canceltaskdeprecated)(const char *taskId, unsigned int length, unsigned int cancelResult) | Cancels a download task. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_PauseTask](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_pausetaskdeprecated)(const char *taskId) | Pauses a download task. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_ShowCellularDataConfirmation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_showcellulardataconfirmationdeprecated)(const char *taskId, unsigned int length, unsigned int showResult) | Displays a mobile data reminder pop-up to the user. |
| [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) *[HMS_ModuleInstall_CreateStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_createstatuscallbackdeprecated)([ModuleInstall_OnStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback) | Creates a callback for listening for the download progress. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_On](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_ondeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) **callback) | Listens for the download progress. |
| void [HMS_ModuleInstall_ReleaseStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_releasestatuscallbackdeprecated)([ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_statuscallbackdeprecated) *statusCallback) | Releases the callback used for download progress listening. |
| [ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_Off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_offdeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex) | Cancels the download progress listener. |
