---
title: "Obtaining and Accessing a User Directory"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-dir-permission
fileName: request-dir-permission
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > User Files"
updated: "2026-12-02 11:50:04"
---
# Obtaining and Accessing a User Directory

#### Obtaining and Accessing a User Directory (ArkTS)

You can use [ohos.file.environment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-environment) to allow a third-party application to access files in a user directory.

**Constraints**

- To use this method, ensure that the device has the following system capability: SystemCapability.FileManagement.File.Environment.FolderObtain. Currently, 2-in-1 devices are supported.
  Starting from API version 26.0.0, tablet devices are supported.
  ```
  if (!canIUse('SystemCapability.FileManagement.File.Environment.FolderObtain')) {
      console.error('this api is not supported on this device');
      return;
  }
  ```
- The public directory obtaining API is used only to obtain the public directory path and does not verify the public directory access permission. To access a public directory, you must apply for the corresponding public directory access permission. When a third-party app needs to access a public directory, it must request the user to grant the Download directory permission, Documents directory permission, or Desktop directory permission. For details, see Requesting User Authorization.

#### Example

1. Obtain a user directory.
  ```
  function getUserDirExample() {
    try {
      const downloadPath = Environment.getUserDownloadDir();
      console.info(`Succeeded in getting user download dir: ${downloadPath}`);
      const documentsPath = Environment.getUserDocumentDir();
      console.info(`Succeeded in getting user document dir: ${documentsPath}`);
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to get user dir. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
2. Access files in the **Download** directory.
  ```
  function readUserDownloadDirExample(context: common.UIAbilityContext) {
    try {
      // Obtain the path to the Download directory.
      const downloadPath = Environment.getUserDownloadDir();
      console.info(`Succeeded in getting user download dir: ${downloadPath}`);
      const dirPath = context.filesDir;
      // List the files in the Download directory and copy them to the sandbox directory.
      let fileList: string[] = fileIo.listFileSync(downloadPath);
      fileList.forEach((file, index) => {
        console.info(`${downloadPath} ${index}: ${file}`);
        if (fileIo.statSync(`${downloadPath}/${file}`).isFile()) {
          fileIo.copyFileSync(`${downloadPath}/${file}`, `${dirPath}/${file}`);
        }
      });
      // List the files in the sandbox directory.
      fileList = fileIo.listFileSync(dirPath);
      fileList.forEach((file, index) => {
        console.info(`Succeeded in listing file, ${dirPath} ${index}: ${file}`);
      });
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to read user download dir. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```
3. Save a file to the **Download** directory.
  ```
  function writeUserDownloadDirExample() {
    // Check whether the caller has the READ_WRITE_DOWNLOAD_DIRECTORY permission. If not, apply for the permission from the user.
    try {
      // Obtain the path to the Download directory.
      const downloadPath = Environment.getUserDownloadDir();
      console.info(`Succeeded in getting user download dir: ${downloadPath}`);
      // Save temp.txt to the Download directory.
      const file = fileIo.openSync(`${downloadPath}/temp.txt`, fileIo.OpenMode.CREATE | fileIo.OpenMode.READ_WRITE);
      fileIo.writeSync(file.fd, 'write a message');
      fileIo.closeSync(file);
    } catch (error) {
      const err: BusinessError = error as BusinessError;
      console.error(`Failed to write user download dir. Code: ${err.code}, message: ${err.message}`);
    }
  }
  ```

#### Obtaining and Accessing a User Directory (C/C++)

In addition to accessing public directories through ArkTS, you can also access directories through C/C++ APIs. For details, see [oh_environment.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-environment-h).

**Constraints**

- The device must have SystemCapability.FileManagement.File.Environment.FolderObtain.
- When a third-party app needs to access a public directory, it must request the user to grant the Download directory permission, Documents directory permission, or Desktop directory permission through a pop-up authorization. For details, see Requesting User Authorization.

#### Available APIs

For details about the APIs, see [oh_environment.h](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-environment-h).

| API | Description |
| --- | --- |
| FileManagement_ErrCode OH_Environment_GetUserDownloadDir (char **result) | Obtains the sandbox path of the user's **Download** directory. Supported on 2-in-1 devices. Supported on tablet devices starting from API version 26.0.0. |
| FileManagement_ErrCode OH_Environment_GetUserDesktopDir (char **result) | Obtains the sandbox path of the user's **Desktop** directory. Supported on 2-in-1 devices. Supported on tablet devices starting from API version 26.0.0. |
| FileManagement_ErrCode OH_Environment_GetUserDocumentDir (char **result) | Obtains the sandbox path of the user's **Document** directory. Supported on 2-in-1 devices. Supported on tablet devices starting from API version 26.0.0. |

#### How to Develop

**Adding Dynamic Link Libraries**

Add the following libraries to **CMakeLists.txt**.

```
target_link_libraries(entry PUBLIC libohenvironment.so libhilog_ndk.z.so)
```

1. Call **OH_Environment_GetUserDownloadDir** to obtain the sandbox path of the user **Download** directory. The memory allocated by **malloc()** must be released using **free()** after use. The sample code is as follows:
  ```
  void GetUserDownloadDirExample()
  {
      char *downloadPath = nullptr;
      FileManagement_ErrCode ret = OH_Environment_GetUserDownloadDir(&downloadPath);
      if (ret == 0) {
          OH_LOG_INFO(LOG_APP, "Succeeded in getting user download directory, download path=%{public}s", downloadPath);
      } else {
          OH_LOG_ERROR(LOG_APP, "Failed to get download path, error code is %{public}d", ret);
      }
      free(downloadPath);
  }
  ```
2. Call **OH_Environment_GetUserDownloadDir** to obtain the sandbox path of the user **Download** directory and view the files in the **Download** directory. The sample code is as follows:
  ```
  void ScanUserDownloadDirPathExample()
  {
      // Obtain the Download path.
      char *downloadPath = nullptr;
      FileManagement_ErrCode ret = OH_Environment_GetUserDownloadDir(&downloadPath);
      if (ret == 0) {
          OH_LOG_INFO(LOG_APP, "Succeeded in scanning user download directory, path=%{public}s", downloadPath);
      } else {
          OH_LOG_ERROR(LOG_APP, "Failed to get download path, error code is %{public}d", ret);
          return;
      }
      // View the files in the Download directory.
      struct dirent **namelist = nullptr;
      int num = scandir(downloadPath, &namelist, nullptr, nullptr);
      if (num < 0) {
          free(downloadPath);
          OH_LOG_ERROR(LOG_APP, "Failed to scan directory");
          return;
      }
  
      for (int i = 0; i < num; i++) {
          OH_LOG_INFO(LOG_APP, "Succeeded in scanning directory, file name is %{public}s", namelist[i]->d_name);
      }
      free(downloadPath);
      for (int i = 0; i < num; i++) {
          free(namelist[i]);
      }
      free(namelist);
  }
  ```
3. Call **OH_Environment_GetUserDownloadDir** to obtain the sandbox path of the user **Download** directory and save **temp.txt** to the **Download** directory. The sample code is as follows:
  ```
  void WriteUserDownloadDirPathExample()
  {
      // Obtain the Download path.
      char *downloadPath = nullptr;
      FileManagement_ErrCode ret = OH_Environment_GetUserDownloadDir(&downloadPath);
      if (ret == 0) {
          OH_LOG_INFO(LOG_APP, "Succeeded in getting user download directory, path=%{public}s", downloadPath);
      } else {
          OH_LOG_ERROR(LOG_APP, "Failed to get download path, error code is %{public}d", ret);
          return;
      }
      // Save a file to the Download directory.
      std::string filePath = std::string(downloadPath) + "/temp.txt";
      free(downloadPath);
  
      std::ofstream outfile;
      outfile.open(filePath.c_str());
      if (!outfile) {
          OH_LOG_ERROR(LOG_APP, "Failed to open file");
          return;
      }
      std::string msg = "Write a message";
      outfile.write(msg.c_str(), msg.size());
      outfile.close();
  }
  ```
