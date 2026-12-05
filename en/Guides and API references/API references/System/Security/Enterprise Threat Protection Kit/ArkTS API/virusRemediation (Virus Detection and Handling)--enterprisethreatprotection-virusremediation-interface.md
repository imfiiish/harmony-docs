---
title: "virusRemediation (Virus Detection and Handling)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface
fileName: enterprisethreatprotection-virusremediation-interface
lang: en
section: "Guides and API references > API references > System > Security > Enterprise Threat Protection Kit > ArkTS API"
updated: "2026-12-02 12:00:34"
---
# virusRemediation (Virus Detection and Handling)

The virus detection and handling function aims to ensure data security and provide security protection apps with the capabilities to scan for and handle threat files and terminate threat processes. Its main functions include file opening, app directory scanning, file isolation, restoration of isolated files, deletion of isolated files, query of isolated files, and process termination. This function is available only to security protection apps that have obtained the required [permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/permissions-for-enterprise-apps#ohospermissionscan_remediate_virus).

**Since**: 6.1.1(24)

#### Modules to Import

```
import { virusRemediation } from '@kit.EnterpriseThreatProtectionKit';
```

#### IsolatedFileInfo

Describes information about an isolated file.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| id | string | No | No | Isolation ID. The value is in UUID format and contains 36 characters. |
| absolutePath | string | No | No | Original path of a file. |
| size | number | No | No | File size, in bytes. |
| isolatedTime | number | No | No | File isolation time, in milliseconds. |

#### ScanTargetType

Enumerates the types of objects to be scanned.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

| Name | Value | Description |
| --- | --- | --- |
| BUNDLE | 0 | App installation package directory. |
| SANDBOX | 1 | App el2 data directory |

#### ScanCallback

Defines the callback listener class for the scanning result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

#### onReceive

onReceive(paths: string[]): void

Defines the callback function for the file directory scanning result.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| paths | string[] | Yes | List of absolute paths to files to be scanned. |

**Example**

```
let onReceive: (paths: string[]) => void = (files: Array<string>) => {
  files.forEach((value: string, index: number) => {
    console.info(`Succeeded in getting file: ${value}.`);
  })
};
```

#### onComplete

onComplete(): void

Defines the callback function triggered when a file directory scan task is complete.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Example**

```
let onComplete: () => void = () => {
  console.info(`Query completed`);
};
```

#### onError

onError(code: number, message: string): void

Defines the callback function triggered when an error occurs during a file directory scan.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| code | number | Yes | Error code. |
| message | string | Yes | Error message. |

**Example**

```
let onError: (code: number, message: string) => void = (code: number, message: string) => {
  console.error(`Query error, error code: ${code}, message: ${message}`);
};
```

#### QueryCallback

Defines the callback class for querying isolated file information.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

#### onQuery

onQuery(files: IsolatedFileInfo[]): void

Defines the callback function triggered when the query result of isolated file information is returned.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| files | [IsolatedFileInfo](#isolatedfileinfo)[] | Yes | List of isolated files. |

**Example**

```
let onQuery: (files: virusRemediation.IsolatedFileInfo[]) => void = (files: virusRemediation.IsolatedFileInfo[]) => {
  files.forEach((value: virusRemediation.IsolatedFileInfo, index: number) => {
    console.info(`Succeeded in getting isolated file, file id: ${value.id}.`);
  })
};
```

#### onComplete

onComplete(): void

Defines the callback function triggered when a query of isolated files is complete.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Example**

```
let onComplete: () => void = () => {
  console.info(`Query completed`);
};
```

#### onError

onError(code: number, message: string): void

Defines the callback function triggered when an error occurs during a query of isolated files.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| code | number | Yes | Error code. |
| message | string | Yes | Error message. |

**Example**

```
let onError: (code: number, message: string) => void = (code: number, message: string) => {
  console.error(`Query error, error code: ${code}, message: ${message}`);
};
```

#### scanBundleFiles

scanBundleFiles(type: ScanTargetType, callback: ScanCallback, bundleName?: string, batchNum?: number): void

Scans the target app directory. Before calling this API, ensure that you have obtained the required permissions and the input parameters meet the specifications. Otherwise, the calling will fail. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [ScanTargetType](#scantargettype) | Yes | Type of an object to be scanned. The value can be **0** or **1**. Other values are invalid. The value **0** indicates **BUNDLE**, that is, the directory of the app installation package. The value **1** indicates the **SANDBOX**, that is, the directory of the app data encrypted at the EL2 level. Select **BUNDLE** when you need to scan the installation package directory of a specific app. |
| callback | [ScanCallback](#scancallback) | Yes | Callback function used to return the file list and scanning completion notification. |
| bundleName | string | No | Name of an app package to be scanned. If this parameter is left empty, files of all apps that can be scanned are returned. |
| batchNum | number | No | Number of files returned by the callback function in each scan batch. The value range is [1, 200]. If the value is out of this range, the parameter setting is invalid and the scanning task is not executed. If this parameter is left empty, the default value **100** is used. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023802002 | Access and disposal denied for this path. The target path does not meet the access restrictions or handling restrictions, such as permission levels and app sandbox restrictions. Check whether the path meets the access and handling restrictions. |

**Example**

```
// Start a file scanning task and specify a callback function to process the file path received during the scanning, scanning completion notification, and error information.
function startFileScanTask() {
  // Callback function for receiving the scanning result, which is used to process the list of file paths obtained through scanning.
  let onReceive: (paths: string[]) => void = (files: Array<string>) => {
    files.forEach((value: string, index: number) => {
      console.info(`Succeeded in getting file: ${value}.`);
    })
  };
  let onComplete: () => void = () => {
    console.info(`Scan completed`);
  };
  let onError: (code: number, message: string) => void = (code: number, message: string) => {
    console.error(`Scan error, error code: ${code}, message: ${message}`);
  }
  let scanFileCallback: virusRemediation.ScanCallback = {
    onReceive: onReceive,
    onComplete: onComplete,
    onError: onError
  };
  // Call the scanBundleFiles method to scan files in the app installation package directory and use the scanFileCallback API to process the result.
  try {
    virusRemediation.scanBundleFiles(virusRemediation.ScanTargetType.BUNDLE, scanFileCallback);
  } catch (error) {
    console.error(`Failed to scan bundle files. Error: ${error}`);
  }
}
```

#### openFile

openFile(path: string): Promise<number>

Opens a file. This API returns the result asynchronously through a promise.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-introduction#file-access-restrictions). The path length is not limited. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the FD of the file opened. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023802001 | File not found. The target path is incorrectly configured or the file has been deleted. Verify the target path and file status. |
| 1023802002 | Access and disposal denied for this path. The target path does not meet the access restrictions or handling restrictions, such as permission levels and app sandbox restrictions. Check whether the path meets the access and handling restrictions. |
| 1023803001 | Access to other users' files is restricted. The file resources are not under the current user account. Verify the identity of the current user and change the path to a valid one. |
| 1023804001 | Invalid file type. Currently, only single files can be handled. Directories are not supported. Check whether the path contains a single file. If not, change the target to a single file and perform the operation again. |

**Example**

```
import { fileIo } from '@kit.CoreFileKit';

function openFilePromise() {
  // Target file path. This path is used as an example. Replace it with the actual path specified by the user.
  let path: string = '/example/path/to/file.txt';
  virusRemediation.openFile(path).then((fd: number) => {
    console.info(`Succeeded in opening file. path: ${path} , fd: ${fd}.`);
    fileIo.closeSync(fd);
  }).catch((err: BusinessError) => {
    console.error(`Failed to open file. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### queryIsolatedFiles

queryIsolatedFiles(callback: QueryCallback, batchNum?: number): void

Queries isolated files. This API uses an asynchronous callback to return the result.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | [QueryCallback](#querycallback) | Yes | Callback function used to return the list of isolated files and notify the user that the query is complete after all information is successfully returned. |
| batchNum | number | No | Number of files returned by the callback function in each scan batch. The value range is [1, 200]. If the value is out of this range, the parameter setting is invalid and the query task is not executed. If this parameter is left empty, the default value **100** is used. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |

**Example**

```
function startQueryTask() {
  // Callback for querying information about isolated files.
  let onQuery: (files: virusRemediation.IsolatedFileInfo[]) => void = (files: virusRemediation.IsolatedFileInfo[]) => {
    files.forEach((value: virusRemediation.IsolatedFileInfo, index: number) => {
      console.info(`Succeeded in getting isolated file, file id: ${value.id}.`);
    })
  };
  // Notification indicating that the query of isolated file information is complete.
  let onComplete: () => void = () => {
    console.info(`Query completed`);
  };
  // Error report for querying isolated file information.
  let onError: (code: number, message: string) => void = (code: number, message: string) => {
    console.error(`Query error, error code: ${code}, message: ${message}`);
  }
  let cb: virusRemediation.QueryCallback = {
    onQuery: onQuery,
    onComplete: onComplete,
    onError: onError
  };
  try {
    virusRemediation.queryIsolatedFiles(cb);
  } catch (error) {
    console.error(`Failed to get isolated file. Error: ${error}`);
  }
}
```

#### isolateThreatFile

isolateThreatFile(path: string): Promise<string>

Isolates files in a specified path. Before calling this API, ensure that the path is correct and valid and that the disk space in the isolation zone is sufficient. This API returns the result asynchronously through a promise.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of the files to be isolated. The path length is not limited. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the isolation ID. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023802001 | File not found. The target path is incorrectly configured or the file has been deleted. Verify the target path and file status. |
| 1023802002 | Access and disposal denied for this path. The target path does not meet the access restrictions or handling restrictions, such as permission levels and app sandbox restrictions. Check whether the path meets the access and handling restrictions. |
| 1023803001 | Access to other users' files is restricted. The file resources are not under the current user account. Verify the identity of the current user and change the path to a valid one. |
| 1023804001 | Invalid file type. Currently, only single files can be handled. Directories are not supported. Check whether the path contains a single file. If not, change the target to a single file and perform the operation again. |
| 1023804002 | Disposal is not supported. Please handle it manually. The target path is the app package path. You are advised to handle it in the following ways: 1. Prohibit the app from running. 2. Uninstall the app. Check whether the path is the app package path and select a proper handling method. |
| 1023805001 | Quarantine storage space is full. The disk in the isolation zone is full or has reached the upper capacity limit. Check the space usage and status of the current isolation zone. |

**Example**

```
function isolateFilePromise() {
  // Target file path. This path is used as an example. Replace it with the actual path specified by the user.
  let path: string = '/data/service/el2/test/test.txt';
  virusRemediation.isolateThreatFile(path).then((id: string) => {
    console.info(`Succeeded in isolating file. path: ${path} , id: ${id}.`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to isolate file. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### restoreIsolatedFile

restoreIsolatedFile(id: string): Promise<string>

Restores a file with a specified isolation ID. This API returns the result asynchronously through a promise.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Isolation ID of a file to be restored. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<string> | Promise used to return the path of a restored file. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023802003 | Existed same file in the restored path. The restoration fails because new and old files have the same name. Check whether duplicate file names exist in the restoration path. You can rename the files or delete the old files to rectify the fault. |
| 1023803001 | Access to other users' files is restricted. The file resources are not under the current user account. Verify the identity of the current user and change the path to a valid one. |
| 1023804003 | Invalid operation. The requested ID is in an incorrect format or is invalid. Check whether the isolation ID is the same as that stored in the app and whether the file corresponding to the isolation ID is in the isolated state (that is, there is an isolation record that has not been released). |
| 1023806001 | Database corruption detected. The table structure is abnormal or the connection fails. Run preliminary self-check commands or view logs to obtain detailed error information. |

**Example**

```
function restoreFilePromise() {
  // Isolation ID of a file, which can be obtained by calling the queryIsolatedFiles() API.
  let id: string = 'example-id-12345';
  virusRemediation.restoreIsolatedFile(id).then((path: string) => {
    console.info(`Succeeded in restoring file. restore path: ${path} , id: ${id}.`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to restore file. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### removeIsolatedFile

removeIsolatedFile(id: string): Promise<void>

Deletes a file with a specified isolation ID. This API returns the result asynchronously through a promise.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since**: 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| id | string | Yes | Isolation ID of a file to be deleted. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023803001 | Access to other users' files is restricted. The file resources are not under the current user account. Verify the identity of the current user and change the path to a valid one. |
| 1023804003 | Invalid operation. The requested ID is in an incorrect format or is invalid. Check whether the isolation ID is the same as that stored in the app and whether the file corresponding to the isolation ID is in the isolated state (that is, there is an isolation record that has not been released). |
| 1023806001 | Database corruption detected. The table structure is abnormal or the connection fails. Run preliminary self-check commands or view logs to obtain detailed error information. |

**Example**

```
function removeIsolatedFilePromise() {
  // Isolation ID of a file, which can be obtained by calling the queryIsolatedFiles() API.
  let id: string = 'example-id-12345';
  virusRemediation.removeIsolatedFile(id).then(() => {
    console.info(`Succeeded in removing file.`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to remove file. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### terminateProcess

terminateProcess(pid: number): Promise<void>

Terminates a running process. This API returns the result asynchronously through a promise.

**Required permissions**: ohos.permission.SCAN_REMEDIATE_VIRUS

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.PCService.VirusRemediation

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| pid | number | Yes | ID of the threat process to be terminated. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-threat-protection).

| Error Code | Error Message |
| --- | --- |
| 201 | Permission denied. The application calls an API without the required permission. Check the permission required to call the API and make sure the application has the permission. |
| 1023801001 | System service exception. The system is in an insecure state (for example, the device is not unlocked), or there is a hardware failure. Ensure that the system status is normal and try again. |
| 1023807001 | Process not found. The specified process does not exist or has already terminated. Ensure the provided process ID is valid. |
| 1023807002 | Access and disposal are denied for this process. The process is protected and cannot be terminated or accessed. Ensure the process is not a critical system process and termination is permitted. |
| 1023807003 | Access to other users' processes is not allowed. The target process belongs to a different user and cannot be accessed. Only operate on processes owned by the current user or run with elevated privileges. |

**Example**

```
function terminateProcessPromise() {
  let pid: number = 0;
  virusRemediation.terminateProcess(pid).then(() => {
    console.info(`Succeeded in terminating process.`);
  }).catch((err: BusinessError) => {
    if (err.code === 1023807001) {
      console.error('Process not found.');
    } else if (err.code === 1023807002) {
      console.error('Access and disposal are denied for this process.');
    } else if (err.code === 1023807003) {
      console.error(`Access to other users' processes is not allowed.`);
    } else {
      console.error(`Failed to terminate process. Code: ${err.code}, message: ${err.message}.`);
    }
  });
}
```
