---
title: "Managing Sidebar Folders (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/filemanagerservice-capi-sidebar
fileName: filemanagerservice-capi-sidebar
lang: en
section: "Guides and API references > Guides > Application Services > File Manager Service Kit"
updated: "2026-12-02 11:48:21"
---
# Managing Sidebar Folders (C/C++)

Starting from API version 26.0.1, you can add cloud drive sync folders to the file manager sidebar for management.

#### Use Cases

After a cloud drive app adds a sync folder to the file manager sidebar, users can access the folder directly in the file manager without opening the cloud drive app. Typical scenarios include:

- Adding a folder to the sidebar: Add a cloud drive sync folder to the sidebar. Use iconResId to specify the icon displayed in the sidebar, and set properties such as the display name and folder alias.
- Removing a folder from the sidebar: Remove a folder that is no longer needed in the sidebar.
- Setting a folder icon: Set a custom icon for the folder in the main view of the file manager. This icon is independent of the icon displayed in the sidebar.
- Resetting a folder icon: Restore the default icon for the folder in the main view of the file manager. This does not affect how the folder is displayed in the sidebar.

#### API Description

| API | Description |
| --- | --- |
| [HMS_FileManagerService_AddToSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_addtosidebar)(HMS_FileManagerService_SupportFolderType folderType, const HMS_FileManagerService_SidebarFolder *sidebarFolder) | Adds a folder to the sidebar. |
| [HMS_FileManagerService_RemoveFromSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_removefromsidebar)(HMS_FileManagerService_SupportFolderType folderType, const char *uri) | Removes a folder from the sidebar. |
| [HMS_FileManagerService_SetFolderIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_setfoldericon)(HMS_FileManagerService_SupportFolderType folderType, const char *uri, const char *iconResId) | Sets a folder icon. |
| [HMS_FileManagerService_UnSetFolderIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_unsetfoldericon)(HMS_FileManagerService_SupportFolderType folderType, const char *uri) | Resets a folder icon. |

#### Development Procedure

1. Link the related dynamic library in the CMake script.
  ```
  find_library(filemanager-service-lib libfilemanager_service_ndk.z.so)
  target_link_libraries(entry PUBLIC ${filemanager-service-lib})
  target_link_libraries(entry PUBLIC libhilog_ndk.z.so)
  ```
2. Import the header file.
  ```
  #include "FileManagerServiceKit/filemanager_service.h"
  #include <hilog/log.h>
  ```
3. Apply for permissions. Before using this API, declare the required permission **ohos.permission.SYNC_ROOT_MANAGER** in the **module.json5** file. For details, please refer to [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).
4. When you need to display a sync folder in the file manager sidebar, create a sidebar folder information object and call [HMS_FileManagerService_AddToSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_addtosidebar) to add the folder to the sidebar.
  ```
  HMS_FileManagerService_SidebarFolder folder{};
  folder.uri = "file://docs/storage/Users/currentUser/Documents/cloudFolder";
  folder.iconResId = "icon_cloud_folder";
  folder.displayNameResId = "str_cloud_folder_name";
  folder.alias = "cloudFolder";
  
  HMS_FileManagerService_ErrCode ret = HMS_FileManagerService_AddToSidebar(
      HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD, &folder);
  if (ret != HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "AddToSidebar failed, ret=%{public}d", static_cast<int32_t>(ret));
      return ret;
  }
  OH_LOG_INFO(LOG_APP, "AddToSidebar success");
  ```
5. When you need to set a custom icon for a sidebar folder, call [HMS_FileManagerService_SetFolderIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_setfoldericon) to set the folder icon.
  ```
  HMS_FileManagerService_ErrCode ret = HMS_FileManagerService_SetFolderIcon(
      HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD,
      "file://docs/storage/Users/currentUser/Documents/cloudFolder",
      "icon_custom");
  if (ret != HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "SetFolderIcon failed, ret=%{public}d", static_cast<int32_t>(ret));
      return ret;
  }
  OH_LOG_INFO(LOG_APP, "SetFolderIcon success");
  ```
6. When the custom icon is no longer needed, call [HMS_FileManagerService_UnSetFolderIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_unsetfoldericon) to reset the folder icon to its default.
  ```
  HMS_FileManagerService_ErrCode ret = HMS_FileManagerService_UnSetFolderIcon(
      HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD,
      "file://docs/storage/Users/currentUser/Documents/cloudFolder");
  if (ret != HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "UnSetFolderIcon failed, ret=%{public}d", static_cast<int32_t>(ret));
      return ret;
  }
  OH_LOG_INFO(LOG_APP, "UnSetFolderIcon success");
  ```
7. When a folder no longer needs to be displayed in the sidebar, call [HMS_FileManagerService_RemoveFromSidebar](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-filemanager-service-h#hms_filemanagerservice_removefromsidebar) to remove it from the sidebar.
  ```
  HMS_FileManagerService_ErrCode ret = HMS_FileManagerService_RemoveFromSidebar(
      HMS_FILEMANAGERSERVICE_FOLDER_TYPE_CLOUD,
      "file://docs/storage/Users/currentUser/Documents/cloudFolder");
  if (ret != HMS_FILEMANAGERSERVICE_ERRCODE_SUCCESS) {
      OH_LOG_ERROR(LOG_APP, "RemoveFromSidebar failed, ret=%{public}d", static_cast<int32_t>(ret));
      return ret;
  }
  OH_LOG_INFO(LOG_APP, "RemoveFromSidebar success");
  ```
