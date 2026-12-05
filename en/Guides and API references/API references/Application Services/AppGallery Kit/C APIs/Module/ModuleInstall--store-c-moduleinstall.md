---
title: "ModuleInstall"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall
fileName: store-c-moduleinstall
lang: en
section: "Guides and API references > API references > Application Services > AppGallery Kit > C APIs > Module"
updated: "2026-12-02 11:55:08"
---
# ModuleInstall

#### Overview

Provides the on-demand distribution capability offered by AppGallery Kit.

**Since:** 5.0.3(15)

#### Summary

#### Files

| Name | Description |
| --- | --- |
| [module_install.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-module_install) | Declares the APIs provided by the on-demand distribution capability. |
| [module_install_v2.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-c-module_install_v2) | Declares the APIs provided by the on-demand distribution capability. |

#### Types

| Name | Description |
| --- | --- |
| typedef struct [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) | Module information. |
| typedef struct [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) | Module installation result. |
| typedef struct [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) | Module installation status callback. |
| typedef void (*[ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated))(char *bundleName, char *eventInfo) | Listener callback. |
| typedef struct [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) | Module information. |
| typedef struct [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) | Module installation result. |
| typedef struct [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) | Module installation status callback. |
| typedef void (*[HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback)) (char *bundleName, char *eventInfo) | Listener callback. |

#### Enumerations

| Name | Description |
| --- | --- |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) { E_NO_ERROR = 0, E_PARAMS = 401, E_QUERY_MODULE = 1006500001, E_REPEATED_CALL = 1006500002, E_CONNECT_SA = 1006500004, E_OFF_WITHOUT_ON = 1006500006, E_CONNECT_SERVICE_EXTENSION = 1006500007, E_WRITE_PARAM = 1006500008, E_REQUEST_SERVER = 1006500009, E_RESPONSE_INVALID = 1006500010, E_INNER_ERROR = 1006500011, E_INTERNAL_COMMUNICATION = 1006500012, E_INVALID_TASK_ID = 1006500013 } | Enumerates error codes. |
| [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated) { INSTALLED = 0, NOT_INSTALLED = 1 } | Enumerates installation statuses. |
| [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated) { MODULE_ALREADY_EXISTS = -8, MODULE_UNAVAILABLE = -7, INVALID_REQUEST = -6, NETWORK_ERROR = -5, INVOKER_VERIFICATION_FAILED = -4, FOREGROUND_REQUIRED = -3, ACTIVE_SESSION_LIMIT_EXCEEDED = -2, FAILURE = -1, SUCCESS = 0, DOWNLOAD_WAIT_WIFI = 1 } | Enumerates request codes. |
| [ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated) { CREATE_TASK_FAILED = -4, HIGHER_VERSION_INSTALLED = -3, TASK_ALREADY_EXISTS = -2, TASK_UNFOUND = -1, TASK_CREATED = 0, DOWNLOADING = 1, DOWNLOAD_PAUSED = 2, DOWNLOAD_WAITING = 3, DOWNLOAD_SUCCESSFUL = 4, DOWNLOAD_FAILED = 5, DOWNLOAD_WAIT_FOR_WIFI = 6, INSTALL_WAITING = 20, INSTALLING = 21, INSTALL_SUCCESSFUL = 22, INSTALL_FAILED = 23 } | Enumerates task statuses. |
| typedef enum [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) { HMS_MODULEINSTALL_NO_ERROR = 0, HMS_MODULEINSTALL_PARAM_INVALID = 401, HMS_MODULEINSTALL_QUERY_MODULE_FAILED = 1006500001, HMS_MODULEINSTALL_REPEATED_CALL = 1006500002, HMS_MODULEINSTALL_CONNECT_SA_FAILED= 1006500004, HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED = 1006500006, HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED = 1006500007, HMS_MODULEINSTALL_WRITE_PARAM_FAILED = 1006500008, HMS_MODULEINSTALL_REQUEST_SERVER_FAILED = 1006500009, HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED = 1006500010, HMS_MODULEINSTALL_INNER_ERROR = 1006500011, HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED= 1006500012, HMS_MODULEINSTALL_TASK_ID_INVALID = 1006500013 } | Enumerates error codes. |
| typedef enum [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus) { HMS_MODULEINSTALL_STATUS_INSTALLED = 0, HMS_MODULEINSTALL_STATUS_NOT_INSTALLED = 1 } | Enumerates installation statuses. |
| typedef enum [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode) { HMS_MODULEINSTALL_CODE_MODULE_ALREADY_EXISTS = -8, HMS_MODULEINSTALL_CODE_MODULE_UNAVAILABLE = -7, HMS_MODULEINSTALL_CODE_INVALID_REQUEST = -6, HMS_MODULEINSTALL_CODE_NETWORK_ERROR = -5, HMS_MODULEINSTALL_CODE_INVALID_INVOKER = -4, HMS_MODULEINSTALL_CODE_FOREGROUND_REQUIRED = -3, HMS_MODULEINSTALL_CODE_ACTIVE_SESSION_LIMIT_EXCEEDED = -2, HMS_MODULEINSTALL_CODE_FAILURE = -1, HMS_MODULEINSTALL_CODE_SUCCESS = 0, HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI = 1 } | Enumerates request codes. |
| typedef enum [HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus) { HMS_MODULEINSTALL_TASK_CREATE_FAILED = -4, HMS_MODULEINSTALL_TASK_HIGHER_VERSION_INSTALLED = -3, HMS_MODULEINSTALL_TASK_ALREADY_EXISTS= -2, HMS_MODULEINSTALL_TASK_UNFOUND = -1, HMS_MODULEINSTALL_TASK_CREATED = 0, HMS_MODULEINSTALL_TASK_DOWNLOADING = 1, HMS_MODULEINSTALL_TASK_DOWNLOAD_PAUSED = 2, HMS_MODULEINSTALL_TASK_DOWNLOAD_WAITING = 3, HMS_MODULEINSTALL_TASK_DOWNLOAD_SUCCESSFUL = 4, HMS_MODULEINSTALL_TASK_DOWNLOAD_FAILED = 5, HMS_MODULEINSTALL_TASK_DOWNLOAD_WAIT_FOR_WIFI = 6, HMS_MODULEINSTALL_TASK_INSTALL_WAITING = 20, HMS_MODULEINSTALL_TASK_INSTALLING = 21, HMS_MODULEINSTALL_TASK_INSTALL_SUCCESSFUL = 22, HMS_MODULEINSTALL_TASK_INSTALL_FAILED = 23 } | Enumerates task statuses. |

#### Functions

| Name | Description |
| --- | --- |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_GetInstalledModule](#hms_moduleinstall_getinstalledmoduledeprecated)(const char *moduleName, unsigned int length, [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) **installedModule) | Queries whether a module has been installed. |
| char *[HMS_ModuleInstall_GetInstalledModuleName](#hms_moduleinstall_getinstalledmodulenamedeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module name. |
| int [HMS_ModuleInstall_GetInstalledModuleType](#hms_moduleinstall_getinstalledmoduletypedeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module type. |
| [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated) [HMS_ModuleInstall_GetModuleInstallStatus](#hms_moduleinstall_getmoduleinstallstatusdeprecated)(const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule) | Obtains the module installation status. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_FetchModules](#hms_moduleinstall_fetchmodulesdeprecated)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult) | Requests to download a module. |
| [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated) [HMS_ModuleInstall_GetFetchModulesRequestCode](#hms_moduleinstall_getfetchmodulesrequestcodedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download request code. |
| [ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated) [HMS_ModuleInstall_GetFetchModulesTaskStatus](#hms_moduleinstall_getfetchmodulestaskstatusdeprecated)( const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download task status. |
| char *[HMS_ModuleInstall_GetFetchModulesTaskId](#hms_moduleinstall_getfetchmodulestaskiddeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download task ID. |
| char *[HMS_ModuleInstall_GetFetchModulesDesc](#hms_moduleinstall_getfetchmodulesdescdeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the module download description. |
| char *[HMS_ModuleInstall_GetFetchModules](#hms_moduleinstall_getfetchmodulesdeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the name of the downloaded module. |
| int [HMS_ModuleInstall_GetFetchModulesTotalSize](#hms_moduleinstall_getfetchmodulestotalsizedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the total download size of the module. |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSize](#hms_moduleinstall_getfetchmodulesdownloadedsizedeprecated)(const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult) | Obtains the downloaded size of the module. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_CancelTask](#hms_moduleinstall_canceltaskdeprecated)(const char *taskId, unsigned int length, unsigned int cancelResult) | Cancels a download task. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_PauseTask](#hms_moduleinstall_pausetaskdeprecated)(const char *taskId) | Pauses a download task. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_ShowCellularDataConfirmation](#hms_moduleinstall_showcellulardataconfirmationdeprecated)(const char *taskId, unsigned int length, unsigned int showResult) | Displays a mobile data reminder pop-up. |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *[HMS_ModuleInstall_CreateStatusCallback](#hms_moduleinstall_createstatuscallbackdeprecated)([ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback) | Creates a callback for listening for the download progress. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_On](#hms_moduleinstall_ondeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) **callback) | Listens for the download progress. |
| void [HMS_ModuleInstall_ReleaseStatusCallback](#hms_moduleinstall_releasestatuscallbackdeprecated)([ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *statusCallback) | Releases the callback used for download progress listening. |
| [ModuleInstall_ErrCode](#moduleinstall_errcodedeprecated) [HMS_ModuleInstall_Off](#hms_moduleinstall_offdeprecated)(const char *bundleName, unsigned int length, unsigned int appIndex) | Cancels the download progress listener. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_GetInstalledModuleV2](#hms_moduleinstall_getinstalledmodulev2)(const char *moduleName, unsigned int length, [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) **installedModule) | Queries whether a module has been installed. |
| char *[HMS_ModuleInstall_GetInstalledModuleNameV2](#hms_moduleinstall_getinstalledmodulenamev2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module name. |
| int [HMS_ModuleInstall_GetInstalledModuleTypeV2](#hms_moduleinstall_getinstalledmoduletypev2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module type. |
| [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus) [HMS_ModuleInstall_GetModuleInstallStatusV2](#hms_moduleinstall_getmoduleinstallstatusv2)(const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module installation status. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_FetchModulesV2](#hms_moduleinstall_fetchmodulesv2)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) **fetchModulesResult) | Requests to download a module. |
| [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode) [HMS_ModuleInstall_GetFetchModulesRequestCodeV2](#hms_moduleinstall_getfetchmodulesrequestcodev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download request code. |
| [HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus) [HMS_ModuleInstall_GetFetchModulesTaskStatusV2](#hms_moduleinstall_getfetchmodulestaskstatusv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download task status. |
| char *[HMS_ModuleInstall_GetFetchModulesTaskIdV2](#hms_moduleinstall_getfetchmodulestaskidv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download task ID. |
| char *[HMS_ModuleInstall_GetFetchModulesDescV2](#hms_moduleinstall_getfetchmodulesdescv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download description. |
| char *[HMS_ModuleInstall_GetFetchModulesV2](#hms_moduleinstall_getfetchmodulesv2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the name of the downloaded module. |
| int [HMS_ModuleInstall_GetFetchModulesTotalSizeV2](#hms_moduleinstall_getfetchmodulestotalsizev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the total download size of the module. |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2](#hms_moduleinstall_getfetchmodulesdownloadedsizev2)(const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the downloaded size of the module. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_CancelTaskV2](#hms_moduleinstall_canceltaskv2)(const char *taskId, unsigned int length, unsigned int cancelResult) | Cancels a download task. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_ShowCellularDataConfirmationV2](#hms_moduleinstall_showcellulardataconfirmationv2)(const char *taskId, unsigned int length, unsigned int showResult) | Displays a mobile data reminder pop-up to the user. |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *[HMS_ModuleInstall_CreateStatusCallbackV2](#hms_moduleinstall_createstatuscallbackv2)([HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback) *onStatusCallback) | Creates a callback for listening for the download progress. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_OnV2](#hms_moduleinstall_onv2)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) **callback) | Listens for the download progress. |
| void [HMS_ModuleInstall_ReleaseStatusCallbackV2](#hms_moduleinstall_releasestatuscallbackv2)([HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *statusCallback) | Releases the callback used for download progress listening. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_OffV2](#hms_moduleinstall_offv2)(const char *bundleName, unsigned int length, unsigned int appIndex) | Cancels the download progress listener. |
| [HMS_ModuleInstall_ErrCode](#hms_moduleinstall_errcode) [HMS_ModuleInstall_PauseTaskV2](#hms_moduleinstall_pausetaskv2)(const char *taskId) | Pauses a download task. |

#### Type Description

#### ModuleInstall_InstalledModule(deprecated)

```
typedef struct ModuleInstall_InstalledModule ModuleInstall_InstalledModule
```

**Description**

Module information.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_InstalledModule

#### ModuleInstall_FetchModulesResult(deprecated)

```
typedef struct ModuleInstall_FetchModulesResult ModuleInstall_FetchModulesResult
```

**Description**

Module installation result.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_FetchModulesResult

#### ModuleInstall_StatusCallback(deprecated)

```
typedef struct ModuleInstall_StatusCallback ModuleInstall_StatusCallback
```

**Description**

Module installation status callback.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_StatusCallback

#### ModuleInstall_OnStatusCallback(deprecated)

```
typedef void (*ModuleInstall_OnStatusCallback)(char *bundleName, char *eventInfo)
```

**Description**

Listener callback.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_OnStatusCallback

**Parameters:**

| Parameter | Description |
| --- | --- |
| char *bundleName | App package name. |
| char *eventInfo | Callback information. |

#### HMS_ModuleInstall_InstalledModule

```
typedef struct HMS_ModuleInstall_InstalledModule HMS_ModuleInstall_InstalledModule
```

**Description**

Module information.

**Since:** 26.0.1

#### HMS_ModuleInstall_FetchModulesResult

```
typedef struct HMS_ModuleInstall_FetchModulesResult HMS_ModuleInstall_FetchModulesResult
```

**Description**

Module installation result.

**Since:** 26.0.1

#### HMS_ModuleInstall_StatusCallback

```
typedef struct HMS_ModuleInstall_StatusCallback HMS_ModuleInstall_StatusCallback
```

**Description**

Module installation status callback.

**Since:** 26.0.1

#### HMS_ModuleInstall_OnStatusCallback

```
typedef void (*HMS_ModuleInstall_OnStatusCallback)(char *bundleName, char *eventInfo)
```

**Description**

Listener callback.

**Since:** 26.0.1

**Parameters:**

| Parameter | Description |
| --- | --- |
| char *bundleName | App package name. |
| char *eventInfo | Callback information. |

#### Enumeration Description

#### ModuleInstall_ErrCode(deprecated)

```
enum ModuleInstall_ErrCode
```

**Description**

Enumerates error codes.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_ErrCode

| Value | Description |
| --- | --- |
| E_NO_ERROR = 0 | Successful. |
| E_PARAMS = 401 | Invalid parameter. |
| E_QUERY_MODULE = 1006500001 | Failed to call an API of the Bundle Manager Service (BMS). |
| E_REPEATED_CALL = 1006500002 | The API is called repeatedly with the same input. |
| E_CONNECT_SA = 1006500004 | Service exception. |
| E_OFF_WITHOUT_ON = 1006500006 | Not used together with the [HMS_ModuleInstall_On](#hms_moduleinstall_ondeprecated) API. |
| E_CONNECT_SERVICE_EXTENSION = 1006500007 | Failed to connect to the service. |
| E_WRITE_PARAM = 1006500008 | Failed to write parameters. |
| E_REQUEST_SERVER = 1006500009 | Failed to request the service. |
| E_RESPONSE_INVALID = 1006500010 | Response parameters cannot be parsed. |
| E_INNER_ERROR = 1006500011 | Internal error. |
| E_INTERNAL_COMMUNICATION = 1006500012 | Internal communication error. **Since:** 26.0.0 |
| E_INVALID_TASK_ID = 1006500013 | Invalid task ID. **Since:** 26.0.0 |

#### ModuleInstall_InstallStatus(deprecated)

```
enum ModuleInstall_InstallStatus
```

**Description**

Enumerates installation statuses.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_InstallStatus

| Value | Description |
| --- | --- |
| INSTALLED = 0 | Installed. |
| NOT_INSTALLED = 1 | Not installed. |

#### ModuleInstall_RequestCode(deprecated)

```
enum ModuleInstall_RequestCode
```

**Description**

Enumerates request codes for on-demand download.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_RequestCode

| Value | Description |
| --- | --- |
| MODULE_ALREADY_EXISTS = -8 | The module already exists. |
| MODULE_UNAVAILABLE = -7 | The module does not exist or does not match the device. |
| INVALID_REQUEST = -6 | The request is invalid because it contains inaccurate information. |
| NETWORK_ERROR = -5 | The request fails due to a network error. |
| INVOKER_VERIFICATION_FAILED = -4 | The caller information is abnormal. |
| FOREGROUND_REQUIRED = -3 | On-demand loading is allowed only when the app is running in the foreground. |
| ACTIVE_SESSION_LIMIT_EXCEEDED = -2 | The request is denied because at least one download task is in progress. |
| FAILURE = -1 | Failed. |
| SUCCESS = 0 | Successful. |
| DOWNLOAD_WAIT_WIFI = 1 | Mobile data is in use. Call the [HMS_ModuleInstall_ShowCellularDataConfirmation](#hms_moduleinstall_showcellulardataconfirmationdeprecated) API to ask the user whether to use mobile data for the download. |

#### ModuleInstall_TaskStatus(deprecated)

```
enum ModuleInstall_TaskStatus
```

**Description**

Enumerates task statuses.

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_TaskStatus

| Value | Description |
| --- | --- |
| CREATE_TASK_FAILED = -4 | Failed to create a download task. |
| HIGHER_VERSION_INSTALLED = -3 | The same or a later version already exists on the user's device. |
| TASK_ALREADY_EXISTS = -2 | The download task already exists. |
| TASK_UNFOUND = -1 | No download task exists. |
| TASK_CREATED = 0 | A download task is created successfully. |
| DOWNLOADING = 1 | Downloading. |
| DOWNLOAD_PAUSED = 2 | Paused. |
| DOWNLOAD_WAITING = 3 | Pending download. |
| DOWNLOAD_SUCCESSFUL = 4 | Download successful. |
| DOWNLOAD_FAILED = 5 | Download failed. |
| DOWNLOAD_WAIT_FOR_WIFI = 6 | Scheduled to download with Wi-Fi. |
| INSTALL_WAITING = 20 | Waiting to install. |
| INSTALLING = 21 | Installing. |
| INSTALL_SUCCESSFUL = 22 | Installation completed. |
| INSTALL_FAILED = 23 | Installation failed. |

#### HMS_ModuleInstall_ErrCode

```
enum HMS_ModuleInstall_ErrCode
```

**Description**

Enumerates error codes.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_MODULEINSTALL_NO_ERROR = 0 | Successful. |
| HMS_MODULEINSTALL_PARAM_INVALID = 401 | Invalid parameter. |
| HMS_MODULEINSTALL_QUERY_MODULE_FAILED = 1006500001 | Failed to call an API of the Bundle Manager Service (BMS). |
| HMS_MODULEINSTALL_REPEATED_CALL = 1006500002 | The API is called repeatedly with the same input. |
| HMS_MODULEINSTALL_CONNECT_SA_FAILED = 1006500004 | Service exception. |
| HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED = 1006500006 | Not used together with the [HMS_ModuleInstall_OnV2](#hms_moduleinstall_onv2) API. |
| HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED = 1006500007 | Failed to connect to the service. |
| HMS_MODULEINSTALL_WRITE_PARAM_FAILED = 1006500008 | Failed to write parameters. |
| HMS_MODULEINSTALL_REQUEST_SERVER_FAILED = 1006500009 | Failed to request the service. |
| HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED = 1006500010 | Response parameters cannot be parsed. |
| HMS_MODULEINSTALL_INNER_ERROR = 1006500011 | Internal error. |
| HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED = 1006500012 | Internal communication error. |
| HMS_MODULEINSTALL_TASK_ID_INVALID = 1006500013 | Invalid task ID. |

#### HMS_ModuleInstall_InstallStatus

```
enum HMS_ModuleInstall_InstallStatus
```

**Description**

Enumerates installation statuses.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_MODULEINSTALL_STATUS_INSTALLED = 0 | Installed. |
| HMS_MODULEINSTALL_STATUS_NOT_INSTALLED = 1 | Not installed. |

#### HMS_ModuleInstall_RequestCode

```
enum HMS_ModuleInstall_RequestCode
```

**Description**

Enumerates request codes for on-demand download.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_MODULEINSTALL_CODE_MODULE_ALREADY_EXISTS = -8 | The module already exists. |
| HMS_MODULEINSTALL_CODE_MODULE_UNAVAILABLE = -7 | The module does not exist or does not match the device. |
| HMS_MODULEINSTALL_CODE_INVALID_REQUEST = -6 | The request is invalid because it contains inaccurate information. |
| HMS_MODULEINSTALL_CODE_NETWORK_ERROR = -5 | The request fails due to a network error. |
| HMS_MODULEINSTALL_CODE_INVALID_INVOKER = -4 | The caller information is abnormal. |
| HMS_MODULEINSTALL_CODE_FOREGROUND_REQUIRED = -3 | On-demand loading is allowed only when the app is running in the foreground. |
| HMS_MODULEINSTALL_CODE_ACTIVE_SESSION_LIMIT_EXCEEDED = -2 | The request is denied because at least one download task is in progress. |
| HMS_MODULEINSTALL_CODE_FAILURE = -1 | Failed. |
| HMS_MODULEINSTALL_CODE_SUCCESS = 0 | Successful. |
| HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI = 1 | Mobile data is used. Call [HMS_ModuleInstall_ShowCellularDataConfirmationV2](#hms_moduleinstall_showcellulardataconfirmationv2) to prompt users to confirm whether to use mobile data for download. |

#### HMS_ModuleInstall_TaskStatus

```
enum HMS_ModuleInstall_TaskStatus
```

**Description**

Enumerates task statuses.

**Since:** 26.0.1

| Value | Description |
| --- | --- |
| HMS_MODULEINSTALL_TASK_CREATE_FAILED = -4 | Failed to create a download task. |
| HMS_MODULEINSTALL_TASK_HIGHER_VERSION_INSTALLED = -3 | The same or a later version already exists on the user's device. |
| HMS_MODULEINSTALL_TASK_ALREADY_EXISTS = -2 | The same or a later version already exists on the user's device. |
| HMS_MODULEINSTALL_TASK_UNFOUND = -1 | No download task exists. |
| HMS_MODULEINSTALL_TASK_CREATED = 0 | A download task is created successfully. |
| HMS_MODULEINSTALL_TASK_DOWNLOADING = 1 | Downloading. |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_PAUSED = 2 | Paused. |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_WAITING = 3 | Pending download. |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_SUCCESSFUL = 4 | Download successful. |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_FAILED = 5 | Download failed. |
| HMS_MODULEINSTALL_TASK_DOWNLOAD_WAIT_FOR_WIFI = 6 | Scheduled to download with Wi-Fi. |
| HMS_MODULEINSTALL_TASK_INSTALL_WAITING = 20 | Waiting to install. |
| HMS_MODULEINSTALL_TASK_INSTALLING = 21 | Installing. |
| HMS_MODULEINSTALL_TASK_INSTALL_SUCCESSFUL = 22 | Installation completed. |
| HMS_MODULEINSTALL_TASK_INSTALL_FAILED = 23 | Installation failed. |

#### Function Description

#### HMS_ModuleInstall_GetInstalledModule(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_GetInstalledModule(const char *moduleName, unsigned int length,
    ModuleInstall_InstalledModule **installedModule)
```

**Description**

Queries whether a module has been installed.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetInstalledModuleV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *moduleName | Module name. |
| unsigned int length | Length of the module name. A module name can contain a maximum of 512 characters. |
| [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) **installedModule | Module information. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_QUERY_MODULE**: An exception occurs when an API of the BMS is called.

#### HMS_ModuleInstall_GetInstalledModuleName(deprecated)

```
char *HMS_ModuleInstall_GetInstalledModuleName(const ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module name.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetInstalledModuleNameV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | Module information. |

**Returns:**

Module name.

#### HMS_ModuleInstall_GetInstalledModuleType(deprecated)

```
int HMS_ModuleInstall_GetInstalledModuleType(const ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module type.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetInstalledModuleTypeV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | Module information. |

**Returns:**

Module type. For details about the values, please refer to [bundleManager.ModuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#moduletype). When [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated) is **1**, **0** will be returned by default.

#### HMS_ModuleInstall_GetModuleInstallStatus(deprecated)

```
ModuleInstall_InstallStatus HMS_ModuleInstall_GetModuleInstallStatus(const ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module installation status.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetModuleInstallStatusV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_InstalledModule](#moduleinstall_installedmoduledeprecated) *installedModule | Module information. |

**Returns:**

Module installation status. For details, please refer to [ModuleInstall_InstallStatus](#moduleinstall_installstatusdeprecated).

#### HMS_ModuleInstall_FetchModules(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_FetchModules(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, ModuleInstall_FetchModulesResult **fetchModulesResult)
```

**Description**

Requests to download a module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_FetchModulesV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| char **moduleNames | Array of module names. |
| unsigned int moduleNamesLength | Length of the module name array. An array can contain a maximum of 512 characters. |
| [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) **fetchModulesResult | Module installation result. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_CONNECT_SA**: A service exception occurs. **E_CONNECT_SERVICE_EXTENSION**: Service connection fails. **E_WRITE_PARAM**: Failed to write parameters. **E_REQUEST_SERVER**: The service request fails. **E_RESPONSE_INVALID**: The response parameters cannot be parsed. **E_INNER_ERROR**: An internal error occurs.

#### HMS_ModuleInstall_GetFetchModulesRequestCode(deprecated)

```
ModuleInstall_RequestCode HMS_ModuleInstall_GetFetchModulesRequestCode(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download request code.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesRequestCodeV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

On-demand module download request code. For details, please refer to [ModuleInstall_RequestCode](#moduleinstall_requestcodedeprecated).

#### HMS_ModuleInstall_GetFetchModulesTaskStatus(deprecated)

```
ModuleInstall_TaskStatus HMS_ModuleInstall_GetFetchModulesTaskStatus(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download task status.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesTaskStatusV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Module download task status. For details, please refer to [ModuleInstall_TaskStatus](#moduleinstall_taskstatusdeprecated).

#### HMS_ModuleInstall_GetFetchModulesTaskId(deprecated)

```
char *HMS_ModuleInstall_GetFetchModulesTaskId(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download task ID.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesTaskIdV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Task ID.

#### HMS_ModuleInstall_GetFetchModulesDesc(deprecated)

```
char *HMS_ModuleInstall_GetFetchModulesDesc(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download description.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesDescV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Download description.

#### HMS_ModuleInstall_GetFetchModules(deprecated)

```
char* HMS_ModuleInstall_GetFetchModules(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the name of the downloaded module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Name of the downloaded module.

#### HMS_ModuleInstall_GetFetchModulesTotalSize(deprecated)

```
int HMS_ModuleInstall_GetFetchModulesTotalSize(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the total download size of the module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesTotalSizeV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Total download size of the module, in bytes.

#### HMS_ModuleInstall_GetFetchModulesDownloadedSize(deprecated)

```
int HMS_ModuleInstall_GetFetchModulesDownloadedSize(const ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the downloaded size of the module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2

**Parameters:**

| Name | Description |
| --- | --- |
| const [ModuleInstall_FetchModulesResult](#moduleinstall_fetchmodulesresultdeprecated) *fetchModulesResult | Module installation result. |

**Returns:**

Downloaded size of the module.

#### HMS_ModuleInstall_CancelTask(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_CancelTask(const char *taskId, unsigned int length, unsigned int cancelResult)
```

**Description**

Cancels a download task.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_CancelTaskV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |
| unsigned int length | Length of the task ID. A task ID can contain a maximum of 512 characters. |
| unsigned int cancelResult | Download cancellation result. **0**: Successful. **1**: Failed. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_CONNECT_SERVICE_EXTENSION**: Service connection fails. **E_WRITE_PARAM**: Failed to write parameters. **E_REQUEST_SERVER**: The service request fails. **E_RESPONSE_INVALID**: The response parameters cannot be parsed.

#### HMS_ModuleInstall_PauseTask(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_PauseTask(const char *taskId)
```

**Description**

Pauses a download task.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.0

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_PauseTaskV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_INVALID_TASK_ID**: Invalid task ID. **E_INTERNAL_COMMUNICATION**: Internal communication error.

#### HMS_ModuleInstall_ShowCellularDataConfirmation(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_ShowCellularDataConfirmation(const char *taskId, unsigned int length, unsigned int showResult)
```

**Description**

Displays a mobile data reminder pop-up.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_ShowCellularDataConfirmationV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |
| unsigned int length | Length of the task ID. A task ID can contain a maximum of 512 characters. |
| unsigned int showResult | Result of displaying the mobile data reminder pop-up. **0**: Successful. **1**: Failed. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_CONNECT_SERVICE_EXTENSION**: Service connection fails. **E_WRITE_PARAM**: Failed to write parameters. **E_REQUEST_SERVER**: The service request fails. **E_RESPONSE_INVALID**: The response parameters cannot be parsed.

#### HMS_ModuleInstall_CreateStatusCallback(deprecated)

```
ModuleInstall_StatusCallback *HMS_ModuleInstall_CreateStatusCallback(ModuleInstall_OnStatusCallback *onStatusCallback)
```

**Description**

Creates a callback for listening for the download progress.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_CreateStatusCallbackV2

**Parameters:**

| Name | Description |
| --- | --- |
| [ModuleInstall_OnStatusCallback](#moduleinstall_onstatuscallbackdeprecated) *onStatusCallback | Callback for listening for the download progress. |

**Returns:**

Callback for listening for the download progress.

#### HMS_ModuleInstall_On(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_On(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, ModuleInstall_StatusCallback **callback)
```

**Description**

Listens for the download progress.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_OnV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| unsigned int appIndex | App twin index. |
| unsigned int period | Listening period. |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) **callback | Callback for listening for the download progress. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_REPEATED_CALL**: The API is called repeatedly. **E_CONNECT_SA**: A service exception occurs.

#### HMS_ModuleInstall_ReleaseStatusCallback(deprecated)

```
void HMS_ModuleInstall_ReleaseStatusCallback(ModuleInstall_StatusCallback *statusCallback)
```

**Description**

Releases the callback used for download progress listening.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_ReleaseStatusCallbackV2

**Parameters:**

| Name | Description |
| --- | --- |
| [ModuleInstall_StatusCallback](#moduleinstall_statuscallbackdeprecated) *statusCallback | Callback for listening for the download progress. |

#### HMS_ModuleInstall_Off(deprecated)

```
ModuleInstall_ErrCode HMS_ModuleInstall_Off(const char *bundleName, unsigned int length, unsigned int appIndex)
```

**Description**

Cancels the download progress listener.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 5.0.3(15)

**Deprecated since:** 26.0.1

**Substitute:** HMS_ModuleInstall_OffV2

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| unsigned int appIndex | App twin index. |

**Returns:**

**E_NO_ERROR**: The operation is successful. **E_PARAMS**: The input parameters are invalid. **E_OFF_WITHOUT_ON**: The API is not used with the listening API. **E_CONNECT_SA**: A service exception occurs.

#### HMS_ModuleInstall_GetInstalledModuleV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_GetInstalledModuleV2(const char *moduleName, unsigned int length,
    HMS_ModuleInstall_InstalledModule **installedModule)
```

**Description**

Queries whether a module has been installed.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *moduleName | Module name. |
| unsigned int length | Length of the module name. A module name can contain a maximum of 512 characters. |
| [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) **installedModule | Module information. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_QUERY_MODULE_FAILED**: An exception occurs when an API of the BMS is called.

#### HMS_ModuleInstall_GetInstalledModuleNameV2

```
char *HMS_ModuleInstall_GetInstalledModuleNameV2(const HMS_ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module name.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | Module information. |

**Returns:**

Module name.

#### HMS_ModuleInstall_GetInstalledModuleTypeV2

```
int HMS_ModuleInstall_GetInstalledModuleTypeV2(const HMS_ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module type.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | Module information. |

**Returns:**

Module type. For details about the values, please refer to [bundleManager.ModuleType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#moduletype). When [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus) is **1**, **0** will be returned by default.

#### HMS_ModuleInstall_GetModuleInstallStatusV2

```
HMS_ModuleInstall_InstallStatus HMS_ModuleInstall_GetModuleInstallStatusV2(
    const HMS_ModuleInstall_InstalledModule *installedModule)
```

**Description**

Obtains the module installation status.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_InstalledModule](#hms_moduleinstall_installedmodule) *installedModule | Module information. |

**Returns:**

Module installation status. For details, please refer to [HMS_ModuleInstall_InstallStatus](#hms_moduleinstall_installstatus).

#### HMS_ModuleInstall_FetchModulesV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_FetchModulesV2(const char *bundleName, unsigned int length,
    char **moduleNames, unsigned int moduleNamesLength, HMS_ModuleInstall_FetchModulesResult **fetchModulesResult)
```

**Description**

Requests to download a module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| char **moduleNames | Array of module names. |
| unsigned int moduleNamesLength | Length of the module name array. An array can contain a maximum of 512 characters. |
| [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) **fetchModulesResult | Module installation result. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_CONNECT_SA_FAILED**: A service exception occurs. **HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED**: Service connection fails. **HMS_MODULEINSTALL_WRITE_PARAM_FAILED**: Failed to write parameters. **HMS_MODULEINSTALL_REQUEST_SERVER_FAILED**: The service request fails. **HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED**: The response parameters cannot be parsed. **HMS_MODULEINSTALL_INNER_ERROR**: An internal error occurs.

#### HMS_ModuleInstall_GetFetchModulesRequestCodeV2

```
HMS_ModuleInstall_RequestCode HMS_ModuleInstall_GetFetchModulesRequestCodeV2(
    const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download request code.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

On-demand module download request code. For details, please refer to [HMS_ModuleInstall_RequestCode](#hms_moduleinstall_requestcode).

#### HMS_ModuleInstall_GetFetchModulesTaskStatusV2

```
HMS_ModuleInstall_TaskStatus HMS_ModuleInstall_GetFetchModulesTaskStatusV2(
    const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download task status.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Module download task status. For details, please refer to [HMS_ModuleInstall_TaskStatus](#hms_moduleinstall_taskstatus).

#### HMS_ModuleInstall_GetFetchModulesTaskIdV2

```
char *HMS_ModuleInstall_GetFetchModulesTaskIdV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download task ID.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Task ID.

#### HMS_ModuleInstall_GetFetchModulesDescV2

```
char *HMS_ModuleInstall_GetFetchModulesDescV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the module download description.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Module download result description.

#### HMS_ModuleInstall_GetFetchModulesV2

```
char *HMS_ModuleInstall_GetFetchModulesV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the name of the downloaded module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Name of the downloaded module.

#### HMS_ModuleInstall_GetFetchModulesTotalSizeV2

```
int HMS_ModuleInstall_GetFetchModulesTotalSizeV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the total download size of the module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Total download size of the module, in bytes.

#### HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2

```
int HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2(const HMS_ModuleInstall_FetchModulesResult *fetchModulesResult)
```

**Description**

Obtains the downloaded size of the module.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const [HMS_ModuleInstall_FetchModulesResult](#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult | Module installation result. |

**Returns:**

Downloaded size of the module.

#### HMS_ModuleInstall_CancelTaskV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_CancelTaskV2(const char *taskId, unsigned int length,
    unsigned int cancelResult)
```

**Description**

Cancels a download task.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |
| unsigned int length | Length of the task ID. A task ID can contain a maximum of 512 characters. |
| unsigned int cancelResult | Download cancellation result. **0**: Successful. **1**: Failed. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED**: Service connection fails. **HMS_MODULEINSTALL_WRITE_PARAM_FAILED**: Failed to write parameters. **HMS_MODULEINSTALL_REQUEST_SERVER_FAILED**: The service request fails. **HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED**: The response parameters cannot be parsed.

#### HMS_ModuleInstall_PauseTaskV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_PauseTaskV2(const char *taskId)
```

**Description**

Pauses a download task.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_TASK_ID_INVALID**: Invalid task ID. **HMS_MODULEINSTALL_INTERNAL_COMMUNICATION_FAILED**: Internal communication error.

#### HMS_ModuleInstall_ShowCellularDataConfirmationV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_ShowCellularDataConfirmationV2(const char *taskId, unsigned int length,
    unsigned int showResult)
```

**Description**

Displays a mobile data reminder pop-up to the user.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *taskId | Task ID. |
| unsigned int length | Length of the task ID. A task ID can contain a maximum of 512 characters. |
| unsigned int showResult | Result of displaying the mobile data reminder pop-up. **0**: Successful. **1**: Failed. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_CONNECT_SERVICE_FAILED**: Service connection fails. **HMS_MODULEINSTALL_WRITE_PARAM_FAILED**: Failed to write parameters. **HMS_MODULEINSTALL_REQUEST_SERVER_FAILED**: The service request fails. **HMS_MODULEINSTALL_RESPONSE_INVALID_FAILED**: The response parameters cannot be parsed.

#### HMS_ModuleInstall_CreateStatusCallbackV2

```
HMS_ModuleInstall_StatusCallback *HMS_ModuleInstall_CreateStatusCallbackV2(
    HMS_ModuleInstall_OnStatusCallback *onStatusCallback)
```

**Description**

Creates a callback for listening for the download progress.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| [HMS_ModuleInstall_OnStatusCallback](#hms_moduleinstall_onstatuscallback) *onStatusCallback | Callback for listening for the download progress. |

**Returns:**

Callback for listening for the download progress.

#### HMS_ModuleInstall_OnV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_OnV2(const char *bundleName, unsigned int length, unsigned int appIndex,
    unsigned int period, HMS_ModuleInstall_StatusCallback **callback)
```

**Description**

Listens for the download progress.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| unsigned int appIndex | App twin index. |
| unsigned int period | Listening period. |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) **callback | Callback for listening for the download progress. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_REPEATED_CALL**: The API is called repeatedly. **HMS_MODULEINSTALL_CONNECT_SA_FAILED**: A service exception occurs.

#### HMS_ModuleInstall_ReleaseStatusCallbackV2

```
void HMS_ModuleInstall_ReleaseStatusCallbackV2(HMS_ModuleInstall_StatusCallback *statusCallback)
```

**Description**

Releases the callback used for download progress listening.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| [HMS_ModuleInstall_StatusCallback](#hms_moduleinstall_statuscallback) *statusCallback | Callback for listening for the download progress. |

#### HMS_ModuleInstall_OffV2

```
HMS_ModuleInstall_ErrCode HMS_ModuleInstall_OffV2(const char *bundleName, unsigned int length, unsigned int appIndex)
```

**Description**

Cancels the download progress listener.

**System capability:** SystemCapability.AppGalleryService.Distribution.OnDemandInstall

**Since:** 26.0.1

**Parameters:**

| Name | Description |
| --- | --- |
| const char *bundleName | Package name. |
| unsigned int length | Length of the package name. A package name can contain a maximum of 512 characters. |
| unsigned int appIndex | App twin index. |

**Returns:**

**HMS_MODULEINSTALL_NO_ERROR**: The operation is successful. **HMS_MODULEINSTALL_PARAM_INVALID**: The input parameters are invalid. **HMS_MODULEINSTALL_OFF_WITHOUT_ON_FAILED**: The API is not used with the listening API. **HMS_MODULEINSTALL_CONNECT_SA_FAILED**: A service exception occurs.
