---
title: "Persisting Temporary Permissions (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-fileshare-guidelines
fileName: native-fileshare-guidelines
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > User Files > Selecting and Saving User Files"
updated: "2026-12-02 11:50:54"
---
# Persisting Temporary Permissions (C/C++)

#### When to Use

If an application accesses a file by using Picker, the permission for accessing the file will be automatically invalidated after the application exits or the device restarts. To retain the permission for accessing the file, you need to [persist the permission](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-persistpermission#when-to-use). You can use the **FileShare** module to manage persistent permissions on files or directories based on their URIs, including activating, deactivating, and checking these permissions.

#### Available APIs

For details about the APIs, see [oh_file_share.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-file-share-h).

| API | Description |
| --- | --- |
| OH_FileShare_PersistPermission(const FileShare_PolicyInfo *policies, unsigned int policyNum, FileShare_PolicyErrorResult **result, unsigned int *resultNum) | Persists the permissions on files or directories. |
| OH_FileShare_RevokePermission(const FileShare_PolicyInfo *policies, unsigned int policyNum, FileShare_PolicyErrorResult **result, unsigned int *resultNum) | Revokes the permissions from files or directories. |
| OH_FileShare_ActivatePermission(const FileShare_PolicyInfo *policies, unsigned int policyNum, FileShare_PolicyErrorResult **result, unsigned int *resultNum) | Activates multiple file or directory URIs that have been persistently authorized. |
| OH_FileShare_DeactivatePermission(const FileShare_PolicyInfo *policies, unsigned int policyNum, FileShare_PolicyErrorResult **result, unsigned int *resultNum) | Deactivates multiple file or directory URIs that have been persistently authorized. |
| OH_FileShare_CheckPersistentPermission(const FileShare_PolicyInfo *policies, unsigned int policyNum, bool **result, unsigned int *resultNum) | Checks the persistent permissions on files or directories. |
| OH_FileShare_ReleasePolicyErrorResult(FileShare_PolicyErrorResult *errorResult, unsigned int resultNum) | Releases the memory allocated for **FileShare_PolicyErrorResult**. |

#### Constraints

- Before using the **FileShare** APIs, check that your device has SystemCapability.FileManagement.AppFileService.FolderAuthorization.
- Before calling file sharing APIs, you must request the permission: [ohos.permission.FILE_ACCESS_PERSIST](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionfile_access_persist). For details about how to request permissions, see [Workflow for Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/determine-application-mode).
- Starting from API version 26.0.1, permission retention for external storage media is supported. When external storage media, such as a USB flash drive or TF card, is removed, its temporary permissions are cleared, while its persistent permission records are retained for 30 days. When the same medium is reinserted, the system automatically restores the retained persistent permissions to a usable state, without requiring the user to grant permission again. For details, see [Permission Retention for External Storage Media](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/file-persistpermission#permission-retention-for-external-storage-media).

#### How to Develop

The following example describes how to use the FileShare APIs.

**Adding the Dynamic Link Library**

Add the following library to **CMakeLists.txt**.

```
target_link_libraries(sample PUBLIC libohfileshare.so)
```

**Including Header Files**

```
#include <filemanagement/fileshare/oh_file_share.h>
#include <iostream>
```

1. Create a **FileShare_PolicyInfo** instance, call the **OH_FileShare_PersistPermission** API, and set the persistence permission for the URI. The maximum limit of the input parameter **policyNum** is 500.
  ```
  static const uint32_t policyNum = 2;
  char strTestPath1[] = "file://com.example.fileshare/data/storage/el2/base/files/test1.txt";
  char strTestPath2[] = "file://com.example.fileshare/data/storage/el2/base/files/test2.txt";
  FileShare_PolicyInfo policy[policyNum] = {
      {strTestPath1, static_cast<unsigned int>(strlen(strTestPath1)), FileShare_OperationMode::READ_MODE},
      {strTestPath2, static_cast<unsigned int>(strlen(strTestPath2)), FileShare_OperationMode::WRITE_MODE}};
  FileShare_PolicyErrorResult* result = nullptr;
  uint32_t resultNum = 0;
  napi_value napiResult;
  std::string resultStr;
  auto ret = OH_FileShare_PersistPermission(policy, policyNum, &result, &resultNum);
  if (ret != ERR_OK) {
      if (ret == ERR_EPERM && result != nullptr) {
          for (uint32_t i = 0; i < resultNum; i++) {
              std::cout << "error uri: " <<  result[i].uri << std::endl;
              std::cout << "error code: " <<  result[i].code << std::endl;
              std::cout << "error message: " << result[i].message << std::endl;
              // ...
          }
      }
  }
  OH_FileShare_ReleasePolicyErrorResult(result, resultNum);
  ```
2. Call **OH_FileShare_ActivatePermission** to activate the persistent permissions on files. The maximum value of **policyNum** is **500**.
  ```
  auto ret = OH_FileShare_ActivatePermission(policy, policyNum, &result, &resultNum);
  if (ret != ERR_OK) {
      if (ret == ERR_EPERM && result != nullptr) {
          for (uint32_t i = 0; i < resultNum; i++) {
              std::cout << "error uri: " <<  result[i].uri << std::endl;
              std::cout << "error code: " <<  result[i].code << std::endl;
              std::cout << "error message: " << result[i].message << std::endl;
              // ...
          }
      }
  }
  OH_FileShare_ReleasePolicyErrorResult(result, resultNum);
  ```
3. Call **OH_FileShare_DeactivatePermission** to deactivate the persistent permissions on files. The maximum value of **policyNum** is **500**.
  ```
  auto ret = OH_FileShare_DeactivatePermission(policy, policyNum, &result, &resultNum);
  if (ret != ERR_OK) {
      if (ret == ERR_EPERM && result != nullptr) {
          for (uint32_t i = 0; i < resultNum; i++) {
              std::cout << "error uri: " <<  result[i].uri << std::endl;
              std::cout << "error code: " <<  result[i].code << std::endl;
              std::cout << "error message: " << result[i].message << std::endl;
              // ...
          }
      }
  }
  OH_FileShare_ReleasePolicyErrorResult(result, resultNum);
  ```
4. Call **OH_FileShare_RevokePermission** to revoke the persistent permissions from files. The maximum value of **policyNum** is **500**.
  ```
  auto ret = OH_FileShare_RevokePermission(policy, policyNum, &result, &resultNum);
  if (ret != ERR_OK) {
      if (ret == ERR_EPERM && result != nullptr) {
          for (uint32_t i = 0; i < resultNum; i++) {
              std::cout << "error uri: " <<  result[i].uri << std::endl;
              std::cout << "error code: " <<  result[i].code << std::endl;
              std::cout << "error message: " << result[i].message << std::endl;
              // ...
          }
      }
  }
  OH_FileShare_ReleasePolicyErrorResult(result, resultNum);
  ```
5. Call **OH_FileShare_CheckPersistentPermission** to check the persistent permissions on files. The maximum value of **policyNum** is **500**.
  ```
  bool *result = nullptr;
  auto ret = OH_FileShare_CheckPersistentPermission(policy, policyNum, &result, &resultNum);
  if (ret != ERR_OK) {
      if (ret == ERR_EPERM && result != nullptr) {
          for (uint32_t i = 0; i < resultNum && resultNum <= policyNum; i++) {
              std::cout << "uri: " <<  policy[i].uri << std::endl;
              std::cout << "result: " <<  result[i] << std::endl;
              // ...
          }
      }
  }
  std::cout << "retCode: " <<  ret << std::endl;
  free(result);
  ```
