---
title: "On-Demand Feature Distribution (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-moduleinstall_c
fileName: store-moduleinstall_c
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > On-Demand Feature Distribution"
updated: "2026-12-02 11:48:40"
---
# On-Demand Feature Distribution (C/C++)

Starting from version 26.0.0, a new API is added to allow users to pause download tasks.

#### Use Cases

As HarmonyOS apps continue to evolve, their features are becoming increasingly diverse. 80% of users tend to use just 20% of app features, while the remaining features are tailored to specific users. To prevent first-time app downloads from taking too long and using too much users' device space, AppGallery Kit offers on-demand distribution, which allows users to dynamically download enhanced features as needed.

#### Basic Concepts

On-demand distribution: An app is packaged into multiple installation packages, which contain all app code and static resources. The app downloaded from AppGallery contains only basic features. When a user needs to use enhanced features, they can download the corresponding installation packages from the server to their devices.

#### Constraints

- The app must be released on AppGallery.
- On-demand feature distribution supports phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 5.1.1(19), and for cars starting from API version 26.0.1.
- Before using on-demand feature distribution, you need to split your app into a basic package and enhanced feature modules. For details, please refer to [Managing Modules](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-module-management).

#### API Description

On-demand feature distribution provides the following C APIs. For details, please refer to [ModuleInstall](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall).

| API | Description |
| --- | --- |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_GetInstalledModuleV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulev2)(const char *moduleName, unsigned int length, [HMS_ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_installedmodule) **installedModule) | Queries whether a module has been installed. |
| char *[HMS_ModuleInstall_GetInstalledModuleNameV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulenamev2)(const [HMS_ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module name. |
| int [HMS_ModuleInstall_GetInstalledModuleTypeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduletypev2)(const [HMS_ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module type. |
| [HMS_ModuleInstall_InstallStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_installstatus) [HMS_ModuleInstall_GetModuleInstallStatusV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getmoduleinstallstatusv2)(const [HMS_ModuleInstall_InstalledModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_installedmodule) *installedModule) | Obtains the module installation status. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_FetchModulesV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesv2)(const char *bundleName, unsigned int length, char **moduleNames, unsigned int moduleNamesLength, [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) **fetchModulesResult) | Requests to download a module. |
| [HMS_ModuleInstall_RequestCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_requestcode) [HMS_ModuleInstall_GetFetchModulesRequestCodeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesrequestcodev2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download request code. |
| [HMS_ModuleInstall_TaskStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_taskstatus) [HMS_ModuleInstall_GetFetchModulesTaskStatusV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskstatusv2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download task status. |
| char *[HMS_ModuleInstall_GetFetchModulesTaskIdV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskidv2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download task ID. |
| char *[HMS_ModuleInstall_GetFetchModulesDescV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdescv2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the module download description. |
| char *[HMS_ModuleInstall_GetFetchModulesV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesv2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the name of the downloaded module. |
| int [HMS_ModuleInstall_GetFetchModulesTotalSizeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestotalsizev2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the total download size of the module. |
| int [HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdownloadedsizev2)(const [HMS_ModuleInstall_FetchModulesResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesresult) *fetchModulesResult) | Obtains the downloaded size of the module. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_CancelTaskV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_canceltaskv2)(const char *taskId, unsigned int length, unsigned int cancelResult) | Cancels a download task. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_ShowCellularDataConfirmationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_showcellulardataconfirmationv2)(const char *taskId, unsigned int length, unsigned int showResult) | Displays a mobile data reminder pop-up. |
| [HMS_ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_statuscallback) *[HMS_ModuleInstall_CreateStatusCallbackV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_createstatuscallbackv2)([HMS_ModuleInstall_OnStatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_onstatuscallback) *onStatusCallback) | Creates a callback for listening for the download progress. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_OnV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_onv2)(const char *bundleName, unsigned int length, unsigned int appIndex, unsigned int period, [HMS_ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_statuscallback) **callback) | Listens for the download progress. |
| void [HMS_ModuleInstall_ReleaseStatusCallbackV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_releasestatuscallbackv2)([HMS_ModuleInstall_StatusCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_statuscallback) *statusCallback) | Releases the callback used for download progress listening. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_OffV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_offv2)(const char *bundleName, unsigned int length, unsigned int appIndex) | Cancels the download progress listener. |
| [HMS_ModuleInstall_ErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_errcode) [HMS_ModuleInstall_PauseTaskV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_pausetaskv2)(const char *taskId) | Pauses a download task. |

#### Instructions

To use the on-demand distribution capability provided by **ModuleInstall**, add the corresponding header file.

#### Linking the Dynamic Library in the CMake Script

```
target_link_libraries(entry PUBLIC ${module_install_lib})
```

#### Adding the Header File

You can use APIs related to on-demand distribution only after importing the [module_install_v2.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-c-module_install_v2) header file.

Since API version 26.0.1, the header file **<AppGalleryKit/module_install.h>** has been deprecated. Use the header file **<AppGalleryKit/module_install_v2.h>** instead.

```
#include "AppGalleryKit/module_install_v2.h"
```

#### Obtaining Module Installation Information

Before using the on-demand distribution capability, call the [HMS_ModuleInstall_GetInstalledModuleV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulev2) API to check whether the module to be distributed on demand has been installed. Then you can obtain the module name, module type, and module installation status through the [HMS_ModuleInstall_GetInstalledModuleNameV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmodulenamev2), [HMS_ModuleInstall_GetInstalledModuleTypeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getinstalledmoduletypev2), and [HMS_ModuleInstall_GetModuleInstallStatusV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getmoduleinstallstatusv2) APIs, respectively.

Since API version 26.0.1, the **HMS_ModuleInstall_GetInstalledModule**, **HMS_ModuleInstall_GetInstalledModuleName**, **HMS_ModuleInstall_GetInstalledModuleType**, and **HMS_ModuleInstall_GetModuleInstallStatus** APIs have been deprecated. Use the **HMS_ModuleInstall_GetInstalledModuleV2**, **HMS_ModuleInstall_GetInstalledModuleNameV2**, **HMS_ModuleInstall_GetInstalledModuleTypeV2**, and **HMS_ModuleInstall_GetModuleInstallStatusV2** APIs instead.

```
char *moduleName;
HMS_ModuleInstall_InstalledModule *installedModule;
HMS_ModuleInstall_ErrCode ret =
    HMS_ModuleInstall_GetInstalledModuleV2(moduleName, strlen(moduleName), &installedModule);
if (ret == HMS_MODULEINSTALL_NO_ERROR) {
    char *installedModuleName = HMS_ModuleInstall_GetInstalledModuleNameV2(installedModule);
    int moduleType = HMS_ModuleInstall_GetInstalledModuleTypeV2(installedModule);
    int installStatus = HMS_ModuleInstall_GetModuleInstallStatusV2(installedModule);
}
if (installedModule != nullptr) {
    installedModule = nullptr;
}
```

#### Loading a Module on Demand

You can load a module for your app as required through the [HMS_ModuleInstall_FetchModulesV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesv2) API. Then you can obtain the module download information through the [HMS_ModuleInstall_GetFetchModulesRequestCodeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesrequestcodev2), [HMS_ModuleInstall_GetFetchModulesTaskStatusV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskstatusv2), [HMS_ModuleInstall_GetFetchModulesTaskIdV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestaskidv2), [HMS_ModuleInstall_GetFetchModulesDescV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdescv2), [HMS_ModuleInstall_GetFetchModulesV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesv2), [HMS_ModuleInstall_GetFetchModulesTotalSizeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulestotalsizev2), and [HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesdownloadedsizev2) APIs.

Since API version 26.0.1, the **HMS_ModuleInstall_FetchModules**, **HMS_ModuleInstall_GetFetchModulesRequestCode**, **HMS_ModuleInstall_GetFetchModulesTaskStatus**, **HMS_ModuleInstall_GetFetchModulesTaskId**, **HMS_ModuleInstall_GetFetchModulesDesc**, **HMS_ModuleInstall_GetFetchModules**, **HMS_ModuleInstall_GetFetchModulesTotalSize**, and **HMS_ModuleInstall_GetFetchModulesDownloadedSize** APIs have been deprecated. Use the **MS_ModuleInstall_FetchModulesV2**, **HMS_ModuleInstall_GetFetchModulesRequestCodeV2**, **HMS_ModuleInstall_GetFetchModulesTaskStatusV2**, **HMS_ModuleInstall_GetFetchModulesTaskIdV2**, **HMS_ModuleInstall_GetFetchModulesDescV2**, **HMS_ModuleInstall_GetFetchModulesV2**, **HMS_ModuleInstall_GetFetchModulesTotalSizeV2**, and **HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2** APIs instead.

```
char *bundleName;
unsigned int arraySize = 1;
// ...
char **moduleNames = new char *[arraySize];
for (int i = 0; i < arraySize; i++) {
    moduleNames[i] = new char[256];
}
// ...
HMS_ModuleInstall_FetchModulesResult *fetchModulesResult;
HMS_ModuleInstall_ErrCode ret =
    HMS_ModuleInstall_FetchModulesV2(bundleName, strlen(bundleName), moduleNames, arraySize, &fetchModulesResult);
// ...
if (ret == HMS_MODULEINSTALL_NO_ERROR) {
    HMS_ModuleInstall_RequestCode code = HMS_ModuleInstall_GetFetchModulesRequestCodeV2(fetchModulesResult);
    HMS_ModuleInstall_TaskStatus taskStatus = HMS_ModuleInstall_GetFetchModulesTaskStatusV2(fetchModulesResult);
    char *taskId = HMS_ModuleInstall_GetFetchModulesTaskIdV2(fetchModulesResult);
    char *desc = HMS_ModuleInstall_GetFetchModulesDescV2(fetchModulesResult);
    char *modules = HMS_ModuleInstall_GetFetchModulesV2(fetchModulesResult);
    int totalSize = HMS_ModuleInstall_GetFetchModulesTotalSizeV2(fetchModulesResult);
    int downloadedSize = HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2(fetchModulesResult);
    // ...
}
if (moduleNames != nullptr) {
    delete[] moduleNames;
    moduleNames = nullptr;
}
if (fetchModulesResult != nullptr) {
    delete fetchModulesResult;
    fetchModulesResult = nullptr;
}
```

#### Pausing a Download Task

Call the [HMS_ModuleInstall_PauseTaskV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_pausetaskv2) API to pause a download task.

Since API version 26.0.1, the **HMS_ModuleInstall_PauseTask** API has been deprecated. Use the **HMS_ModuleInstall_PauseTaskV2** API instead.

```
char *taskId; // Download task ID.
// ...
HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_PauseTaskV2(taskId);
if (ret == HMS_MODULEINSTALL_NO_ERROR) {
    // Download paused successfully.
}
```

#### Resuming a Download Task

After a download task is paused using [HMS_ModuleInstall_PauseTaskV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_pausetaskv2), you can call the [HMS_ModuleInstall_FetchModulesV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_fetchmodulesv2) API to resume the download task from the point where it was paused.

Since API version 26.0.1, the **HMS_ModuleInstall_PauseTask** and **HMS_ModuleInstall_FetchModules** APIs have been deprecated. Use the **HMS_ModuleInstall_PauseTaskV2** and **HMS_ModuleInstall_FetchModulesV2** APIs instead.

```
#include <cstring>
#include "AppGalleryKit/module_install_v2.h"

// ...

// Pause a download task.
void PauseTask() {
    char *taskId;
    HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_PauseTaskV2(taskId);
    if (ret == HMS_MODULEINSTALL_NO_ERROR) {
        // Download paused successfully.
    }
}

// Resume the download task.
void FetchModules() {
    char *bundleName;
    int arraySize = 1;
    char **moduleNames = new char *[arraySize];
    for (int i = 0; i < arraySize; i++) {
        moduleNames[i] = new char[256];
    }
    HMS_ModuleInstall_FetchModulesResult *fetchModulesResult;
    HMS_ModuleInstall_ErrCode ret =
        HMS_ModuleInstall_FetchModulesV2(bundleName, strlen(bundleName), moduleNames, arraySize, &fetchModulesResult);
    if (ret == HMS_MODULEINSTALL_NO_ERROR) {
        HMS_ModuleInstall_TaskStatus taskStatus = HMS_ModuleInstall_GetFetchModulesTaskStatusV2(fetchModulesResult);
        char *taskId = HMS_ModuleInstall_GetFetchModulesTaskIdV2(fetchModulesResult);
        HMS_ModuleInstall_RequestCode code = HMS_ModuleInstall_GetFetchModulesRequestCodeV2(fetchModulesResult);
        if (code == HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI) {
            int showResult;
            HMS_ModuleInstall_ErrCode ret =
                HMS_ModuleInstall_ShowCellularDataConfirmationV2(taskId, strlen(taskId), showResult);
        }
        char *desc = HMS_ModuleInstall_GetFetchModulesDescV2(fetchModulesResult);
        char *modules = HMS_ModuleInstall_GetFetchModulesV2(fetchModulesResult);
        int totalSize = HMS_ModuleInstall_GetFetchModulesTotalSizeV2(fetchModulesResult);
        int downloadedSize = HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2(fetchModulesResult);
    }
    if (moduleNames != nullptr) {
        for (int i = 0; i < arraySize; i++) {
            delete[] moduleNames[i];
        }
        delete[] moduleNames;
        moduleNames = nullptr;
    }
    if (fetchModulesResult != nullptr) {
        delete fetchModulesResult;
        fetchModulesResult = nullptr;
    }
}
```

#### Canceling a Download Task

Call the [HMS_ModuleInstall_CancelTaskV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_canceltaskv2) API to cancel a download task.

Since API version 26.0.1, the **HMS_ModuleInstall_CancelTask** API has been deprecated. Use the **HMS_ModuleInstall_CancelTaskV2** API instead.

```
char *taskId;     // Download task ID.
int cancelResult = 0; // Result of canceling the download task.
// ...
HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_CancelTaskV2(taskId, strlen(taskId), cancelResult);
if (ret == HMS_MODULEINSTALL_NO_ERROR && cancelResult == 0) {
    // Download task canceled successfully.
}
```

#### Displaying a Mobile Data Reminder Pop-up to the User

If **HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI** is returned after the [HMS_ModuleInstall_GetFetchModulesRequestCodeV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_getfetchmodulesrequestcodev2) API is called, you need to call the [HMS_ModuleInstall_ShowCellularDataConfirmationV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_showcellulardataconfirmationv2) API to display the mobile data reminder pop-up.

Since API version 26.0.1, the **HMS_ModuleInstall_GetFetchModulesRequestCode** and **HMS_ModuleInstall_ShowCellularDataConfirmation** APIs have been deprecated. Use the **HMS_ModuleInstall_GetFetchModulesRequestCodeV2** and **HMS_ModuleInstall_ShowCellularDataConfirmationV2** APIs instead.

```
char *taskId;   // Download task ID.
int showResult = 0; // Result of displaying the mobile data reminder pop-up.
// ...
HMS_ModuleInstall_ErrCode ret =
    HMS_ModuleInstall_ShowCellularDataConfirmationV2(taskId, strlen(taskId), showResult);
if (ret == HMS_MODULEINSTALL_NO_ERROR && showResult == 0) {
    // The mobile data reminder pop-up is successfully displayed.
}
```

#### Listening for Download Tasks

#### Defining a Callback to Process the Download Task Status Notification

```
void onEvent(char *bundleName, char *eventInfo) {
    // Handle the callback.
    // ...
}
```

#### Initializing the Download Progress Callback

The app can call [HMS_ModuleInstall_CreateStatusCallbackV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_createstatuscallbackv2) to initialize the download progress callback.

Since API version 26.0.1, the **HMS_ModuleInstall_CreateStatusCallback** API has been deprecated. Use the **HMS_ModuleInstall_CreateStatusCallbackV2** API instead.

```
HMS_ModuleInstall_StatusCallback *statusCallback;
HMS_ModuleInstall_OnStatusCallback onStatusCallback = onEvent;
statusCallback = HMS_ModuleInstall_CreateStatusCallbackV2(&onStatusCallback);
```

#### Listening for the Download Progress

The app can listen for the download progress through the [HMS_ModuleInstall_OnV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_onv2) API.

Since API version 26.0.1, the **HMS_ModuleInstall_On** API has been deprecated. Use the **HMS_ModuleInstall_OnV2** API instead.

```
char *bundleName; // App package name.
int appIndex;     // App twin index.
int period;       // Listening period.
// ...
HMS_ModuleInstall_ErrCode ret =
    HMS_ModuleInstall_OnV2(bundleName, strlen(bundleName), appIndex, period, &statusCallback);
```

#### Canceling the Download Task Listener

The app can cancel the download progress listener through the [HMS_ModuleInstall_OffV2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-c-moduleinstall#hms_moduleinstall_offv2) API.

Since API version 26.0.1, the **HMS_ModuleInstall_Off** API has been deprecated. Use the **HMS_ModuleInstall_OffV2** API instead.

```
char *bundleName; // App package name.
int appIndex;     // App twin index.
// ...
HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_OffV2(bundleName, strlen(bundleName), appIndex);
if (ret == HMS_MODULEINSTALL_NO_ERROR) {
    // The listener is successfully canceled.
}
```

#### Complete Sample Code

Refer to the following example to complete the on-demand distribution process:

```
#include <cstring>
#include "AppGalleryKit/module_install_v2.h"

void GetInstalledModule() {
    char *moduleName;
    HMS_ModuleInstall_InstalledModule *installedModule;
    HMS_ModuleInstall_ErrCode ret =
        HMS_ModuleInstall_GetInstalledModuleV2(moduleName, strlen(moduleName), &installedModule);
    if (ret == HMS_MODULEINSTALL_NO_ERROR) {
        char *installedModuleName = HMS_ModuleInstall_GetInstalledModuleNameV2(installedModule);
        int moduleType = HMS_ModuleInstall_GetInstalledModuleTypeV2(installedModule);
        int installStatus = HMS_ModuleInstall_GetModuleInstallStatusV2(installedModule);
    }
    if (installedModule != nullptr) {
        installedModule = nullptr;
    }
}

void ShowCellularDataConfirmation(char *taskId) {
    int showResult;
    HMS_ModuleInstall_ErrCode ret =
        HMS_ModuleInstall_ShowCellularDataConfirmationV2(taskId, strlen(taskId), showResult);
}

void CancelTask() {
    char *taskId;
    int cancelResult;
    HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_CancelTaskV2(taskId, strlen(taskId), cancelResult);
}

// Pause a download task.
void PauseTask() {
    char *taskId;
    HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_PauseTaskV2(taskId);
    if (ret == HMS_MODULEINSTALL_NO_ERROR) {
        // Download paused successfully.
    }
}

// Resume the download task.
void FetchModules() {
    char *bundleName;
    int arraySize = 1;
    char **moduleNames = new char *[arraySize];
    for (int i = 0; i < arraySize; i++) {
        moduleNames[i] = new char[256];
    }
    HMS_ModuleInstall_FetchModulesResult *fetchModulesResult;
    HMS_ModuleInstall_ErrCode ret =
        HMS_ModuleInstall_FetchModulesV2(bundleName, strlen(bundleName), moduleNames, arraySize, &fetchModulesResult);
    if (ret == HMS_MODULEINSTALL_NO_ERROR) {
        HMS_ModuleInstall_TaskStatus taskStatus = HMS_ModuleInstall_GetFetchModulesTaskStatusV2(fetchModulesResult);
        char *taskId = HMS_ModuleInstall_GetFetchModulesTaskIdV2(fetchModulesResult);
        HMS_ModuleInstall_RequestCode code = HMS_ModuleInstall_GetFetchModulesRequestCodeV2(fetchModulesResult);
        if (code == HMS_MODULEINSTALL_CODE_DOWNLOAD_WAIT_WIFI) {
            int showResult;
            HMS_ModuleInstall_ErrCode ret =
                HMS_ModuleInstall_ShowCellularDataConfirmationV2(taskId, strlen(taskId), showResult);
        }
        char *desc = HMS_ModuleInstall_GetFetchModulesDescV2(fetchModulesResult);
        char *modules = HMS_ModuleInstall_GetFetchModulesV2(fetchModulesResult);
        int totalSize = HMS_ModuleInstall_GetFetchModulesTotalSizeV2(fetchModulesResult);
        int downloadedSize = HMS_ModuleInstall_GetFetchModulesDownloadedSizeV2(fetchModulesResult);
    }
    if (moduleNames != nullptr) {
        for (int i = 0; i < arraySize; i++) {
            delete[] moduleNames[i];
        }
        delete[] moduleNames;
        moduleNames = nullptr;
    }
    if (fetchModulesResult != nullptr) {
        delete fetchModulesResult;
        fetchModulesResult = nullptr;
    }
}

void onEvent(char *bundleName, char *eventInfo) {
    // ...
}

void On() {
    char *bundleName;
    int appIndex;
    int period;
    HMS_ModuleInstall_StatusCallback *statusCallback;
    HMS_ModuleInstall_OnStatusCallback onStatusCallback = onEvent;
    statusCallback = HMS_ModuleInstall_CreateStatusCallbackV2(&onStatusCallback);
    HMS_ModuleInstall_ErrCode ret =
        HMS_ModuleInstall_OnV2(bundleName, strlen(bundleName), appIndex, period, &statusCallback);
}

void Off() {
    char *bundleName;
    int appIndex;
    HMS_ModuleInstall_ErrCode ret = HMS_ModuleInstall_OffV2(bundleName, strlen(bundleName), appIndex);
}
```
