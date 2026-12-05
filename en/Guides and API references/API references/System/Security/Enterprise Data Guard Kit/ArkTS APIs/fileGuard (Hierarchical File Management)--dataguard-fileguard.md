---
title: "fileGuard (Hierarchical File Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard
fileName: dataguard-fileguard
lang: en
section: "Guides and API references > API references > System > Security > Enterprise Data Guard Kit > ArkTS APIs"
updated: "2026-12-02 12:00:34"
---
# fileGuard (Hierarchical File Management)

**fileGuard** allows mobile device management ([MDM](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mdm-kit)) apps to identify enterprise key information asset (KIA) files and prevent their unauthorized outflow, ensuring enterprise-level data security. The service provides functions including scanning all directories for files, identifying KIA files, and preventing these files from being transmitted over the network to untrusted segments.

This service is available only to MDM apps for enterprise security control that have been granted the required permissions.

**Since:** 4.0.0(10)

#### Modules to Import

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
```

#### CommonDirScanType

Enumerates the types of the public directories to scan.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

| Name | Value | Description |
| --- | --- | --- |
| MEDIA_ONLY | 0 | Media library directory. |
| MEDIA_AND_SANDBOX | 1 | Media library and sandbox directory. |

#### SecurityLevel

Enumerates file security levels.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

| Name | Value | Description |
| --- | --- | --- |
| DEFAULT | -1 | File security level not effective. **Since:** 5.1.1(19) |
| EXTERNAL | 0 | Public. |
| INTERNAL | 1 | Internal. |
| SECRET | 2 | Secret. |
| CONFIDENTIAL | 3 | Confidential. |
| TOP_SECRET | 4 | Top secret. |

#### AuthenticateKeyType

Enumerates the key types for HDC authentication.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

| Name | Value | Description |
| --- | --- | --- |
| PUBLIC_KEY | 0 | Public key. |
| PRIVATE_KEY | 1 | Private key. |

#### AuthenticateDeviceType

Enumerates the device types for HDC authentication.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

| Name | Value | Description |
| --- | --- | --- |
| UPPER | 0 | Upper device. |
| LOWER | 1 | Lower device. |

#### ManagedProcessStatus

Enumerates the status of process control policies.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

| Name | Value | Description |
| --- | --- | --- |
| TIME_BASED | 0 | Time-based control. |
| LIFE_LONG | 1 | Lifecycle-long persistent control. |

#### DeletePolicyType

Enumerates the types of policies to be deleted.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

| Name | Value | Description |
| --- | --- | --- |
| ALL_POLICY | 0 | All types of policies to be deleted. |
| NETWORK_POLICY | 1 | Network policy. |
| KIA_LIST | 2 | KIA list. |
| BLUETOOTH_POLICY | 3 | Bluetooth policy. |
| NEARLINK_POLICY | 4 | NearLink policy. |
| TRUST_APP_LIST_POLICY | 5 | App trustlist policy. |
| TAG_1 | 10 | Custom **TAG1** policy. |
| TAG_2 | 11 | Custom **TAG2** policy. |
| TAG_3 | 12 | Custom **TAG3** policy. |
| TAG_4 | 13 | Custom **TAG4** policy. |
| TAG_5 | 14 | Custom **TAG5** policy. |

#### ManagedProcessPolicy

Represents the process control policy.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| status | [ManagedProcessStatus](#managedprocessstatus) | No | No | Status of the process control policy. |
| time | number | No | Yes | Duration of all control policies. After this parameter is set, the duration set based on [updatePolicy](#updatepolicy) will not take effect. When **status** is set to **LIFE_LONG**, this parameter is optional and defaults to **undefined**, and any duration set does not take effect. When **status** is set to **TIME_BASED**, this parameter is mandatory, and the value range is (0, 86400000), in milliseconds. |

#### ManagedProcessInfo

Represents the process control information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pid | number | No | No | PID. |
| policy | string | No | Yes | Control policy type. There are six fixed values: **KIA**, as well as **TAG1** through **TAG5** (case-insensitive). **KIA** indicates that the process is controlled based on the default policy, while **TAG1** through **TAG5** indicate that the process is controlled based on the corresponding custom tag-based policy. If this parameter is not set in [addManagedProcess](#addmanagedprocess), the default control policy is used to control the process. If this parameter is not set in [removeManagedProcess](#removemanagedprocess), all control policies associated with the process are deleted. |

#### FilePathInfo

Represents the file path information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| absolutePath | string | No | No | Absolute file path. |
| uri | string | No | No | File URI. |

#### FileTagInfo

Represents the file tag information.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| securityLevel | number | No | No | Security level of a file. For details, please refer to [SecurityLevel](#securitylevel). |
| tag | string | No | No | File tag information. |

#### ScanFileCallback

Provides callbacks for returning the scanning result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

#### onReceiveFileList

onReceiveFileList(files: Array<string>): void

Defines the callback for the file directory scanning result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| files | Array<string> | Yes | List of absolute paths to files to be scanned. |

**Example:**

```
let onReceiveFileList: (files: string[]) => void = (files: Array<string>) => {
  files.forEach((value: string) => {
    console.info(`Succeeded in getting file: ${value}.`);
  })
};
```

#### onTaskCompleted

onTaskCompleted(count: number): void

Defines the callback triggered when a scan task is complete.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| count | number | Yes | Number of files that are scanned. |

**Example:**

```
let onTaskCompleted: (count: number) => void = (count: number) => {
  console.info(`Succeeded in getting count: ${count}.`);
};
```

#### FileGuard

Provides APIs for hierarchical file management and control, including scanning file directories, setting extended file attributes, and delivering file control policies.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

#### constructor

constructor()

Creates a **FileGuard** object.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Example:**

```
let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
```

#### startFileScanTask

startFileScanTask(type: CommonDirScanType, callback: ScanFileCallback, batchNum?: number): void

Starts to scan files in a public directory. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [CommonDirScanType](#commondirscantype) | Yes | Public directory range to scan. Value: MEDIA_ONLY \| MEDIA_AND_SANDBOX |
| callback | [ScanFileCallback](#scanfilecallback) | Yes | Callback used to return the file list and scanning completion notification. |
| batchNum | number | No | Maximum number of files returned by the callback in each scan batch. The value range is [1, 200]. Any out-of-range value is invalid. By default, 100 files are returned in each scan batch, until the scanning of all files is complete. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
// Callback for the file directory scanning result.
let onReceiveFileList: (files: string[]) => void = (files: Array<string>) => {
  console.info(`Succeeded in getting number of files obtained in each callback: ${files.length}.`);
  files.forEach((value: string) => {
    console.info(`Succeeded in getting file: ${value}.`);
  })
};
// Callback triggered when a scan task is complete.
let onCompleteScanTask: (count: number) => void = (count: number) => {
  console.info(`Succeeded in getting count: ${count}.`);
};
// Scanning result callback.
let scanFileCallback: fileGuard.ScanFileCallback = {
  onReceiveFileList: onReceiveFileList,
  onTaskCompleted: onCompleteScanTask
};
guard.startFileScanTask(fileGuard.CommonDirScanType.MEDIA_ONLY, scanFileCallback);
```

#### startFileScanTask

startFileScanTask(path: string, callback: ScanFileCallback, batchNum?: number): void

Starts to scan files in the specified directory. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Subset of directories in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| callback | [ScanFileCallback](#scanfilecallback) | Yes | Callback used to return the file list and scanning completion notification. |
| batchNum | number | No | Maximum number of files returned by the callback in each scan batch. The value range is [1, 200]. Any out-of-range value is invalid. By default, 100 files are returned in each scan batch, until the scanning of all files is complete. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test';
// Callback for the file directory scanning result.
let onReceiveFileList: (files: string[]) => void = (files: Array<string>) => {
  console.info(`Succeeded in getting number of files obtained in each callback: ${files.length}.`);
  files.forEach((value: string) => {
    console.info(`Succeeded in getting file: ${value}.`);
  })
};
// Callback triggered when a scan task is complete.
let onCompleteScanTask: (count: number) => void = (count: number) => {
  console.info(`Succeeded in getting count: ${count}.`);
};
// Scanning result callback.
let scanFileCallback: fileGuard.ScanFileCallback = {
  onReceiveFileList: onReceiveFileList,
  onTaskCompleted: onCompleteScanTask
};
guard.startFileScanTask(path, scanFileCallback);
```

#### openFile

openFile(path: string, callback: AsyncCallback<number>): void

Opens a file. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). Since API version 26.0.1, you can use [fileUri.getUriFromPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri#fileurigeturifrompath) to convert the file path to a URI and then open the file. |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **data** is the obtained FD. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
guard.openFile(path, (err: BusinessError, fd: number) => {
  if (err) {
    console.error(`Failed to open file. Code: ${err.code}, message: ${err.message}.`);
    return;
  }
  console.info(`Succeeded in opening file. path: ${path}, fd: ${fd}.`);
});
```

#### openFile

openFile(path: string): Promise<number>

Opens a file. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). Since API version 26.0.1, you can use [fileUri.getUriFromPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri#fileurigeturifrompath) to convert the file path to a URI and then open the file. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the FD of the file opened. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
guard.openFile(path).then((fd: number) => {
  console.info(`Succeeded in opening file. path: ${path}, fd: ${fd}.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to open file. Code: ${err.code}, message: ${err.message}.`);
});
```

#### openFileWrite

openFileWrite(path: string, callback: AsyncCallback<number>): void

Opens a file in write-only mode. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER or ohos.permission.FILE_GUARD_FILE_WRITE

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | To read and write files in the [personal data directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction), the **ohos.permission.FILE_GUARD_MANAGER** permission is required. To read and write files in the **/data/app/el2/third-party app sandbox path** directory, the **ohos.permission.FILE_GUARD_FILE_WRITE** permission is required. This permission is supported since API version 26.0.1. |
| callback | AsyncCallback<number> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **data** is the obtained FD. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
guard.openFileWrite(path, (err: BusinessError, fd: number) => {
  if (err) {
    console.error(`Failed to open file in write-only mode. Code: ${err.code}, message: ${err.message}.`);
    return;
  }
  console.info(`Succeeded in opening file in write-only mode. path: ${path}, fd: ${fd}.`);
});
```

#### openFileWrite

openFileWrite(path: string): Promise<number>

Opens a file in write-only mode. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER or ohos.permission.FILE_GUARD_FILE_WRITE

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | To read and write files in the [personal data directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction), the **ohos.permission.FILE_GUARD_MANAGER** permission is required. To read and write files in the **/data/app/el2/third-party app sandbox path** directory, the **ohos.permission.FILE_GUARD_FILE_WRITE** permission is required. This permission is supported since API version 26.0.1. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<number> | Promise used to return the FD of the file opened. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
guard.openFileWrite(path).then((fd: number) => {
  console.info(`Succeeded in opening file in write-only mode. path: ${path}, fd: ${fd}.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to open file in write-only mode. Code: ${err.code}, message: ${err.message}.`);
});
```

#### setFileTag

setFileTag(path: string, level: SecurityLevel, tag: string, callback: AsyncCallback<void>): void

Sets file tag information. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| level | [SecurityLevel](#securitylevel) | Yes | File security level. The options are **EXTERNAL**, **INTERNAL**, **SECRET**, **CONFIDENTIAL**, and **TOP SECRET**. You need to define the level and can use it together with the [queryFileTag](#queryfiletag) API. |
| tag | string | Yes | Tag name. The value is a string of up to 65,536 characters. After a custom tag-based policy is set using the [updatePolicy](#updatepolicy) API, files will be managed and controlled by tag. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
let tag: string = 'test';
guard.setFileTag(path, fileGuard.SecurityLevel.EXTERNAL, tag, (err: BusinessError) => {
  if (err) {
    console.error(`Failed to set file tag. Code: ${err.code}, message: ${err.message}.`);
    return;
  }
  console.info(`Succeeded in setting file tag.`);
});
```

#### setFileTag

setFileTag(path: string, level: SecurityLevel, tag: string): Promise<void>

Sets file tag information. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| level | [SecurityLevel](#securitylevel) | Yes | File security level. The options are **EXTERNAL**, **INTERNAL**, **SECRET**, **CONFIDENTIAL**, and **TOP SECRET**. You need to define the level and can use it together with the [queryFileTag](#queryfiletag) API. |
| tag | string | Yes | Tag name. The value is a string of up to 65,536 characters. After a custom tag-based policy is set using the [updatePolicy](#updatepolicy) API, files will be managed and controlled by tag. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
let tag: string = 'test';
guard.setFileTag(path, fileGuard.SecurityLevel.EXTERNAL, tag).then(() => {
  console.info(`Succeeded in setting file tag.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to set file tag. Code: ${err.code}, message: ${err.message}.`);
});
```

#### setFileCustomTag

setFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void

Sets custom tags for a file. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| tagList | Array<string> | Yes | List of tags. The number of tags cannot exceed 5. A single tag can contain up to 255 characters and cannot contain semicolons (;). |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700103 | Invalid path. |
| 1001700104 | Failed to check the tag list. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
guard.setFileCustomTag(path, tagList, (err: BusinessError) => {
  if (err) {
    console.error(`Failed to set file custom tag. Code: ${err.code}, message: ${err.message}.`);
  } else {
    console.info(`Succeeded in setting file custom tag.`);
  }
});
```

#### setFileCustomTag

setFileCustomTag(path: string, tagList: Array<string>): Promise<void>

Sets custom tags for a file. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| tagList | Array<string> | Yes | List of tags. The number of tags cannot exceed 5. A single tag can contain up to 255 characters and cannot contain semicolons (;). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700103 | Invalid path. |
| 1001700104 | Failed to check the tag list. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
guard.setFileCustomTag(path, tagList).then(() => {
  console.info(`Succeeded in setting file custom tag.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to set file custom tag. Code: ${err.code}, message: ${err.message}.`);
});
```

#### unsetFileCustomTag

unsetFileCustomTag(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void

Cancels custom tags set for a file. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| tagList | Array<string> | Yes | List of tags. The number of tags cannot exceed 5. A single tag can contain up to 255 characters and cannot contain semicolons (;). |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700103 | Invalid path. |
| 1001700104 | Failed to check the tag list. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
guard.unsetFileCustomTag(path, tagList, (err: BusinessError) => {
  if (err) {
    console.error(`Failed to unset file custom tag. Code: ${err.code}, message: ${err.message}.`);
  } else {
    console.info(`Succeeded in unsetting file custom tag.`);
  }
});
```

#### unsetFileCustomTag

unsetFileCustomTag(path: string, tagList: Array<string>): Promise<void>

Cancels custom tags set for a file. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.1.1(19)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| tagList | Array<string> | Yes | List of tags. The number of tags cannot exceed 5. A single tag can contain up to 255 characters and cannot contain semicolons (;). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700103 | Invalid path. |
| 1001700104 | Failed to check the tag list. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
guard.unsetFileCustomTag(path, tagList).then(() => {
  console.info(`Succeeded in unsetting file custom tag.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to unset file custom tag. Code: ${err.code}, message: ${err.message}.`);
});
```

#### queryFileTag

queryFileTag(path: string, callback: AsyncCallback<FileTagInfo>): void

Queries file tag information. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| callback | AsyncCallback<[FileTagInfo](#filetaginfo)> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**, and **data** is the obtained [FileTagInfo](#filetaginfo) object. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
guard.queryFileTag(path, (err: BusinessError, data: fileGuard.FileTagInfo) => {
  if (err) {
    console.error(`Failed to query file tag. Code: ${err.code}, message: ${err.message}.`);
    return;
  }
  console.info(`Succeeded in querying file tag. securityLevel: ${data.securityLevel}, tag: ${data.tag}.`);
});
```

#### queryFileTag

queryFileTag(path: string): Promise<FileTagInfo>

Queries file tag information. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[FileTagInfo](#filetaginfo)> | Promise used to return the file tag information object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/test/test.txt';
guard.queryFileTag(path).then((data: fileGuard.FileTagInfo) => {
  console.info(`Succeeded in querying file tag. securityLevel: ${data.securityLevel}, tag: ${data.tag}.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to query file tag. Code: ${err.code}, message: ${err.message}.`);
});
```

#### getFileUri

getFileUri(path: string, callback: AsyncCallback<FilePathInfo>): void

Obtains the URI of a file. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [personal directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| callback | AsyncCallback<[FilePathInfo](#filepathinfo)> | Yes | Callback used to return the result. If the file URI is obtained successfully, **err** is **undefined**, and **data** is the obtained [FilePathInfo](#filepathinfo) object. Otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/test/test.txt';
guard.getFileUri(path, (err: BusinessError, data: fileGuard.FilePathInfo) => {
  if (err) {
    console.error(`Failed to get file uri. Code: ${err.code}, message: ${err.message}.`);
  } else {
    console.info(`Succeeded in getting file uri. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
  }
});
```

#### getFileUri

getFileUri(path: string): Promise<FilePathInfo>

Obtains the URI of a file. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [personal directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<[FilePathInfo](#filepathinfo)> | Promise used to return the absolute path and URI of the file. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/test/test.txt';
guard.getFileUri(path).then((data: fileGuard.FilePathInfo) => {
  console.info(`Succeeded in getting file uri. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to get file uri. Code: ${err.code}, message: ${err.message}.`);
});
```

#### deleteFile

deleteFile(path: string, callback: AsyncCallback<void>): void

Deletes a file at a specified path. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [personal directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
guard.deleteFile(path, (err: BusinessError) => {
  if (err) {
    console.error(`Failed to delete file. Code: ${err.code}, message: ${err.message}.`);
  } else {
    console.info(`Succeeded in deleting file.`);
  }
});
```

#### deleteFile

deleteFile(path: string): Promise<void>

Deletes a file at a specified path. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Absolute path of a file in the [personal directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let path: string = '/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/test.txt';
guard.deleteFile(path).then(() => {
  console.info(`Succeeded in deleting file.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to delete file. Code: ${err.code}, message: ${err.message}.`);
});
```

#### updatePolicy

updatePolicy(policy: string, callback: AsyncCallback<void>): void

Updates a security control policy. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| policy | string | Yes | Security control policies, encompassing network, file, Bluetooth, NearLink, multi-user management, app trustlist, and five categories of custom tags. Due to [IPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) constraints, up to 100 KB of data can be transferred at a time. - **Network policy** - **net_intercept_toggle**: indicates whether to enable network interception for KIA file transfer. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. - **boundary**: controlled network range. File transfers to IP addresses not within this range will be blocked by default. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.0.0.0-10.255.255.255**. - **netsegment_trustlist**: trusted network range within the controlled network range. File transfers to IP addresses within this range will not be blocked. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.10.0.0-10.100.255.255**. - **netsegment_blocklist**: untrusted network range within the controlled network range. File transfers to IP addresses within this range will be blocked. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.200.0.0-10.200.255.255**. - **default_policy**: The portion of the controlled network range that is neither trusted nor untrusted is categorized as **unspecified_segment**. This field is used to determine whether file transfers to IP addresses within such a range are blocked. The interception rules are as follows: When **default_policy** is set to **0**, file transfers to IP addresses within the **unspecified_segment** range are not blocked. When **default_policy** is set to **1**, file transfers to IP addresses within the **unspecified_segment** range are blocked. - **netsegment_update_type**: network range update mode. The value **0** indicates that the network range information in the newly delivered policy will overwrite the existing information. The value **1** indicates that the newly delivered information will be appended to the existing policy. The default value is **0**. - **net_reject_cache_time**: KIA file transfer control duration. Once a network interception is successfully triggered, any outbound file transfer attempts by the relevant process via the network will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **30** for the default policy and **0** for other user policies. - **File policy** - **usb_intercept_toggle**: indicates whether to enable interception when a KIA file is transferred to a USB flash drive. The options are **1** (yes) and **0** (no). The default value is **0**. - **smb_client_intercept_toggle**: indicates whether to enable interception on a Samba client when a KIA file is transferred via Samba. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. This control policy is supported since API version 6.0.1(21). - **smb_server_intercept_toggle**: indicates whether to enable interception on the Samba server when a KIA file is accessed via Samba. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. This control policy is supported since API version 6.0.1(21). - **new_file_audit_toggle**: indicates whether to enable file creation audit. The options are **1** (yes) and **0** (no). The default value is **0**. After the switch is enabled, the system will report file creation audit events to the audit framework. This control policy is supported since API version 5.1.1(19). - **kia_variant_toggle**: indicates whether to enable KIA file variant control. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. Once enabled, the system will listen to KIA file variant events and support handling these events via a registered callback. This control policy is supported since API version 5.0.3(15). - **audit_filter_toggle**: indicates whether to filter KIA file creation events and KIA file variant events. The value **0** indicates that filtering is disabled and the system records KIA file creation events and KIA file variant events for all process behaviors. The value **1** indicates that filtering is enabled and the system records only KIA file creation events and KIA file variant events under app-specific behaviors. The default value is **0**. This control policy is supported since API version 5.0.3(15). - **print_intercept_toggle**: indicates whether to enable printing control. The options are **1** (yes) and **0** (no). The default value is **0**. Once enabled, the system will block KIA file printing. This control policy is supported since API version 6.1.1(24). - **Bluetooth policy** This control policy is supported since API version 6.0.1(21). - **bluetooth_intercept_toggle**: indicates whether to enable Bluetooth interception. Once this switch is enabled, outbound KIA file transfers via specified Bluetooth protocols will be blocked. The value is a string array consisting of Bluetooth protocol names such as **bt_socket**, **bt_ble**, and **bt_opp**. This parameter is left empty by default. - **bluetooth_intercept_time**: Bluetooth-based file transfer control duration. Once a Bluetooth interception is successfully triggered, any matched file transfer attempts via Bluetooth will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **15** for the default policy and **0** for other user policies. - **NearLink policy** This control policy is supported since API version 6.0.1(21). - **nearlink_intercept_toggle**: indicates whether to enable NearLink interception. Once this switch is enabled, outbound KIA file transfers via specified NearLink protocols will be blocked. The value is a string array consisting of NearLink protocol names such as **nearlink_ssap** and **nearlink_dataTransfer**. This parameter is left empty by default. - **nearlink_intercept_time**: NearLink-based file transfer control duration. Once a NearLink interception is successfully triggered, any matched file transfer attempts via NearLink will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **15** for the default policy and **0** for other user policies. - **Multi-user policy** This control policy is supported since API version 5.1.1(19). - **user_id**: user ID. Once a user ID is set, the delivered control policy will apply exclusively to this user. For a user whose ID is not specified here, the default control policy will be applied. The system preferentially uses a user's dedicated policy. If no dedicated policy is matched, the default policy is used. - **List of trusted apps** - **trust_app_list**: list of trusted apps. Only apps in this list can read KIA files. The value is a string array of [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid). The list is empty by default. This control policy is supported since API version 5.0.3(15). - **kia_file_access_toggle**: indicates whether to restrict KIA file access. The options are **1** (yes) and **0** (no). When access is restricted, only apps with their [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid) added to **trust_app_list** can access KIA files. When access is not restricted, all apps and programs can read KIA files. The default value is **0**. This control policy is supported since API version 6.1.1(24). - **Five categories of custom tags** This control policy is supported since API version 5.1.1(19). The policy supports up to five categories of custom tags. It automatically recognizes files with specified tags and executes control on the files accordingly. - **"tag"**: tag name, which is passed in [setFileTag](#setfiletag), [setFileCustomTag](#setfilecustomtag), or [unsetFileCustomTag](#unsetfilecustomtag) so that files can be managed by tag. By default, this parameter is left empty. - **"usb_intercept_toggle"**: indicates whether to enable interception when a KIA file is transferred to a USB flash drive. The default value is **0**. - **"net_intercept_toggle"**: indicates whether to enable network interception. The default value is **0**. - **"boundary"**: default network range. - **"netsegment_trustlist"**: trusted network range. - **"netsegment_blocklist"**: untrusted network range. The following custom tag-based control policies are supported since API version 26.0.0: - **"smb_client_intercept_toggle"**: indicates whether to enable interception on a Samba client when a KIA file is transferred via Samba. The default value is **0**. - **"smb_server_intercept_toggle"**: indicates whether to enable interception on the Samba server when a KIA file is accessed via Samba. The default value is **0**. - **"print_intercept_toggle"**: indicates whether to enable printing control. The default value is **0**. - **"bluetooth_intercept_toggle"**: indicates whether to enable Bluetooth interception. - **"bluetooth_intercept_time"**: Bluetooth-based file transfer control duration. - **"nearlink_intercept_toggle"**: indicates whether to enable NearLink interception. - **"nearlink_intercept_time"**: NearLink-based file transfer control duration. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

async function updatePolicy() {
  let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
  let userId: number = await accountManager.getOsAccountLocalId();

  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let policy: string = '{' +
    // Network policy.
    '"net_intercept_toggle":1,' +
    '"boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255","192.168.0.0-192.168.255.255"],' +
    '"netsegment_trustlist":["10.10.0.0-10.100.255.255","172.20.0.0-172.20.255.255"],' +
    '"netsegment_blocklist":["10.200.0.0-10.200.255.255","192.168.100.0-192.168.200.255"],' +
    '"default_policy":1,' +
    '"netsegment_update_type": 0,' +
    '"net_reject_cache_time":30,' +
    // File policy.
    '"usb_intercept_toggle":1,' +
    '"smb_client_intercept_toggle":1,' +
    '"smb_server_intercept_toggle":1,' +
    '"new_file_audit_toggle":1,' +
    '"kia_variant_toggle":1,' +
    '"audit_filter_toggle":1,' +
    '"print_intercept_toggle":0,' +
    // Bluetooth policy.
    '"bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '"bluetooth_intercept_time":30,' +
    // NearLink policy.
    '"nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '"nearlink_intercept_time":30,' +
    // Multi-user policy.
    `"user_id": ${userId},` +
    // App trustlist.
    '"trust_app_list":["ohos.app.hap.myapplication_BPch04bPYBrkJX8RAsmiGDbHFaG+BYvhkg4TK4fHQzJOL4VnoBCZU3boBBXGVEB+M/j0X2nnd7KVeyWuEORVxI2g="],' +
    '"kia_file_access_toggle":0,' +
    // Five categories of custom tags.
    '"Tag1":{' +
    '   "tag":"sensitive",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag2":{' +
    '   "tag":"confidential",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag3":{' +
    '   "tag":"public",' +
    '   "usb_intercept_toggle":0,' +
    '   "net_intercept_toggle":0,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag4":{' +
    '   "tag":"general",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":0,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag5":{' +
    '   "tag":"special",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  }' +
    '}';
  guard.updatePolicy(policy, (err: BusinessError) => {
    if (err) {
      console.error(`Failed to update policy. Code: ${err.code}, message: ${err.message}.`);
    } else {
      console.info(`Succeeded in updating policy.`);
    }
  });
}
```

#### updatePolicy

updatePolicy(policy: string): Promise<void>

Updates a security control policy. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| policy | string | Yes | Security control policies, encompassing network, file, Bluetooth, NearLink, multi-user management, app trustlist, and five categories of custom tags. Due to [IPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) constraints, up to 100 KB of data can be transferred at a time. - **Network policy** - **net_intercept_toggle**: indicates whether to enable network interception for KIA file transfer. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. - **boundary**: controlled network range. File transfers to IP addresses not within this range will be blocked by default. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.0.0.0-10.255.255.255**. - **netsegment_trustlist**: trusted network range within the controlled network range. File transfers to IP addresses within this range will not be blocked. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.10.0.0-10.100.255.255**. - **netsegment_blocklist**: untrusted network range within the controlled network range. File transfers to IP addresses within this range will be blocked. The value is a string array of IP network segments (including IPv4 and IPv6 addresses). Network segment example: **10.200.0.0-10.200.255.255**. - **default_policy**: The portion of the controlled network range that is neither trusted nor untrusted is categorized as **unspecified_segment**. This field is used to determine whether file transfers to IP addresses within such a range are blocked. The interception rules are as follows: When **default_policy** is set to **0**, file transfers to IP addresses within the **unspecified_segment** range are not blocked. When **default_policy** is set to **1**, file transfers to IP addresses within the **unspecified_segment** range are blocked. - **netsegment_update_type**: network range update mode. The value **0** indicates that the network range information in the newly delivered policy will overwrite the existing information. The value **1** indicates that the newly delivered information will be appended to the existing policy. The default value is **0**. - **net_reject_cache_time**: KIA file transfer control duration. Once a network interception is successfully triggered, any outbound file transfer attempts by the relevant process via the network will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **30** for the default policy and **0** for other user policies. - **File policy** - **usb_intercept_toggle**: indicates whether to enable interception when a KIA file is transferred to a USB flash drive. The options are **1** (yes) and **0** (no). The default value is **0**. - **smb_client_intercept_toggle**: indicates whether to enable interception on a Samba client when a KIA file is transferred via Samba. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. This control policy is supported since API version 6.0.1(21). - **smb_server_intercept_toggle**: indicates whether to enable interception on the Samba server when a KIA file is accessed via Samba. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. This control policy is supported since API version 6.0.1(21). - **new_file_audit_toggle**: indicates whether to enable file creation audit. The options are **1** (yes) and **0** (no). The default value is **0**. After the switch is enabled, the system will report file creation audit events to the audit framework. This control policy is supported since API version 5.1.1(19). - **kia_variant_toggle**: indicates whether to enable KIA file variant control. The options are **1** (yes) and **0** (no). The default value is **1** for the default policy and **0** for other user policies. Once enabled, the system will listen to KIA file variant events and support handling these events via a registered callback. This control policy is supported since API version 5.0.3(15). - **audit_filter_toggle**: indicates whether to filter KIA file creation events and KIA file variant events. The value **0** indicates that filtering is disabled and the system records KIA file creation events and KIA file variant events for all process behaviors. The value **1** indicates that filtering is enabled and the system records only KIA file creation events and KIA file variant events under app-specific behaviors. The default value is **0**. This control policy is supported since API version 5.0.3(15). - **print_intercept_toggle**: indicates whether to enable printing control. The options are **1** (yes) and **0** (no). The default value is **0**. Once enabled, the system will block KIA file printing. This control policy is supported since API version 6.1.1(24). - **Bluetooth policy** This control policy is supported since API version 6.0.1(21). - **bluetooth_intercept_toggle**: indicates whether to enable Bluetooth interception. Once this switch is enabled, outbound KIA file transfers via specified Bluetooth protocols will be blocked. The value is a string array consisting of Bluetooth protocol names such as **bt_socket**, **bt_ble**, and **bt_opp**. This parameter is left empty by default. - **bluetooth_intercept_time**: Bluetooth-based file transfer control duration. Once a Bluetooth interception is successfully triggered, any matched file transfer attempts via Bluetooth will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **15** for the default policy and **0** for other user policies. - **NearLink policy** This control policy is supported since API version 6.0.1(21). - **nearlink_intercept_toggle**: indicates whether to enable NearLink interception. Once this switch is enabled, outbound KIA file transfers via specified NearLink protocols will be blocked. The value is a string array consisting of NearLink protocol names such as **nearlink_ssap** and **nearlink_dataTransfer**. This parameter is left empty by default. - **nearlink_intercept_time**: NearLink-based file transfer control duration. Once a NearLink interception is successfully triggered, any matched file transfer attempts via NearLink will be blocked throughout the control duration. The value is a positive integer, in seconds. The default value is **15** for the default policy and **0** for other user policies. - **Multi-user policy** This control policy is supported since API version 5.1.1(19). - **user_id**: user ID. Once a user ID is set, the delivered control policy will apply exclusively to this user. For a user whose ID is not specified here, the default control policy will be applied. The system preferentially uses a user's dedicated policy. If no dedicated policy is matched, the default policy is used. - **List of trusted apps** - **trust_app_list**: list of trusted apps. Only apps in this list can read KIA files. The value is a string array of [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid). The list is empty by default. This control policy is supported since API version 5.0.3(15). - **kia_file_access_toggle**: indicates whether to restrict KIA file access. The options are **1** (yes) and **0** (no). When access is restricted, only apps with their [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid) added to **trust_app_list** can access KIA files. When access is not restricted, all apps and programs can read KIA files. The default value is **0**. This control policy is supported since API version 6.1.1(24). - **Five categories of custom tags** This control policy is supported since API version 5.1.1(19). The policy supports up to five categories of custom tags. It automatically recognizes files with specified tags and executes control on the files accordingly. - **"tag"**: tag name, which is passed in [setFileTag](#setfiletag), [setFileCustomTag](#setfilecustomtag), or [unsetFileCustomTag](#unsetfilecustomtag) so that files can be managed by tag. By default, this parameter is left empty. - **"usb_intercept_toggle"**: indicates whether to enable interception when a KIA file is transferred to a USB flash drive. The default value is **0**. - **"net_intercept_toggle"**: indicates whether to enable network interception. The default value is **0**. - **"boundary"**: default network range. - **"netsegment_trustlist"**: trusted network range. - **"netsegment_blocklist"**: untrusted network range. The following custom tag-based control policies are supported since API version 26.0.0: - **"smb_client_intercept_toggle"**: indicates whether to enable interception on a Samba client when a KIA file is transferred via Samba. The default value is **0**. - **"smb_server_intercept_toggle"**: indicates whether to enable interception on the Samba server when a KIA file is accessed via Samba. The default value is **0**. - **"print_intercept_toggle"**: indicates whether to enable printing control. The default value is **0**. - **"bluetooth_intercept_toggle"**: indicates whether to enable Bluetooth interception. - **"bluetooth_intercept_time"**: Bluetooth-based file transfer control duration. - **"nearlink_intercept_toggle"**: indicates whether to enable NearLink interception. - **"nearlink_intercept_time"**: NearLink-based file transfer control duration. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { BusinessError, osAccount } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

async function updatePolicy() {
  let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
  let userId: number = await accountManager.getOsAccountLocalId();

  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let policy: string = '{' +
    // Network policy.
    '"net_intercept_toggle":1,' +
    '"boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255","192.168.0.0-192.168.255.255"],' +
    '"netsegment_trustlist":["10.10.0.0-10.100.255.255","172.20.0.0-172.20.255.255"],' +
    '"netsegment_blocklist":["10.200.0.0-10.200.255.255","192.168.100.0-192.168.200.255"],' +
    '"default_policy":1,' +
    '"netsegment_update_type": 0,' +
    '"net_reject_cache_time":30,' +
    // File policy.
    '"usb_intercept_toggle":1,' +
    '"smb_client_intercept_toggle":1,' +
    '"smb_server_intercept_toggle":1,' +
    '"new_file_audit_toggle":1,' +
    '"kia_variant_toggle":1,' +
    '"audit_filter_toggle":1,' +
    '"print_intercept_toggle":0,' +
    // Bluetooth policy.
    '"bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '"bluetooth_intercept_time":30,' +
    // NearLink policy.
    '"nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '"nearlink_intercept_time":30,' +
    // Multi-user policy.
    `"user_id": ${userId},` +
    // App trustlist.
    '"trust_app_list":["ohos.app.hap.myapplication_BPch04bPYBrkJX8RAsmiGDbHFaG+BYvhkg4TK4fHQzJOL4VnoBCZU3boBBXGVEB+M/j0X2nnd7KVeyWuEORVxI2g="],' +
    '"kia_file_access_toggle":0,' +
    // Five categories of custom tags.
    '"Tag1":{' +
    '   "tag":"sensitive",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag2":{' +
    '   "tag":"confidential",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag3":{' +
    '   "tag":"public",' +
    '   "usb_intercept_toggle":0,' +
    '   "net_intercept_toggle":0,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag4":{' +
    '   "tag":"general",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":0,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  },' +
    '"Tag5":{' +
    '   "tag":"special",' +
    '   "usb_intercept_toggle":1,' +
    '   "net_intercept_toggle":1,' +
    '   "boundary":["10.0.0.0-10.255.255.255","172.16.0.0-172.31.255.255"],' +
    '   "netsegment_trustlist":["10.10.0.0-10.10.255.255"],' +
    '   "netsegment_blocklist":["172.20.0.0-172.20.255.255"],' +
    '   "smb_client_intercept_toggle":1,' +
    '   "smb_server_intercept_toggle":1,' +
    '   "print_intercept_toggle":1,' +
    '   "bluetooth_intercept_toggle":["bt_socket","bt_ble","bt_opp"],' +
    '   "bluetooth_intercept_time":30,' +
    '   "nearlink_intercept_toggle":["nearlink_ssap","nearlink_dataTransfer"],' +
    '   "nearlink_intercept_time":30' +
    '  }' +
    '}';
  guard.updatePolicy(policy).then(() => {
    console.info(`Succeeded in updating policy.`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to update policy. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### getPolicy

getPolicy(): Promise<string | null>

Obtains the content of the control policy that takes effect on the current device. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<string \| null> | Promise used to return the content of the control policy that takes effect on the current device. If no policy is available, **null** is returned. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.getPolicy().then((policy: string | null) => {
  if (policy === null) {
    console.info(`The obtained policy is null.`);
    return;
  }
  console.info(`Succeeded in getting policy. policy length: ${policy.length}`);
  // The returned string is too long and is printed in multiple parts.
  let len: number = 2000; // Print 2000 characters at a time.
  let totalLen: number = policy.length;
  for (let i: number = 0; i < totalLen; i += len) {
    let end: number = Math.min(i + len, totalLen);
    let item: string = policy.substring(i, end);
    console.info(`policy: ${item}`);
  }
}).catch((err: BusinessError) => {
  console.error(`Failed to get policy. Code: ${err.code}, message: ${err.message}.`);
});
```

#### deletePolicy

deletePolicy(type: DeletePolicyType, userId?: number): Promise<void>

Removes policies from the configured policy set based on the types of policies to be removed. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | [DeletePolicyType](#deletepolicytype) | Yes | Enumerated types of policies to be deleted. The value corresponds to the policy information in [updatePolicy](#updatepolicy). |
| userId | number | No | User ID, which is a positive integer. If a user ID is specified, the control policies configured for that user ID are deleted. If no user ID is specified, the corresponding policies are removed from the default control policies. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
import { osAccount, BusinessError } from '@kit.BasicServicesKit';

async function deletePolicy() {
  try {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    // Delete network policies.
    guard.deletePolicy(fileGuard.DeletePolicyType.NETWORK_POLICY).then(() => {
      console.info(`Succeeded in deleting policy.`);
    }).catch((err: BusinessError) => {
      console.error(`Failed to delete policy. Code: ${err.code}, message: ${err.message}.`);
    });

    // Delete all policies of the specified types for a specified user ID.
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    guard.deletePolicy(fileGuard.DeletePolicyType.ALL_POLICY, userId).then(() => {
      console.info(`Succeeded in deleting all policy for userId ${userId}.`);
    }).catch((err: BusinessError) => {
      console.error(`Failed to delete all policy for userId ${userId}. Code: ${err.code}, message: ${err.message}.`);
    });
  } catch (err) {
    console.error(`Failed to test deletePolicy. Code: ${err.code}, message: ${err.message}.`);
  }
}
```

#### setKiaFilelist

setKiaFilelist(filelist: string, callback: AsyncCallback<void>): void

Sets the list of KIA files. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filelist | string | Yes | Due to [IPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) constraints, up to 100 KB of data can be transferred at a time. - **kia_filelist**: list of KIA file absolute paths in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). Related files will be marked as KIA files. - **kia_keyword**: list of controlled file keywords. Files with names containing the specified keywords will be subject to control. - **kia_suffix**: list of controlled file suffixes. Files with names containing the specified suffixes will be subject to control. - **compress_suffix**: list of compressed file suffixes. A compression variant event is reported only when the suffix of a compressed file is in this list. - **user_id**: user ID. Once a user ID is set, the defined list will apply exclusively to the user with this ID. For a user whose ID is not specified here, the default list will be applied. The system preferentially uses a user's dedicated list. If no dedicated list is matched, the default list is used. **user_id** is supported since API version 5.1.1(19). - **kia_update_type**: KIA file update type. When the type is **0**, the new setting will replace the existing setting. When the type is **1**, the new setting will be appended to the existing setting. When the type is **2**, information in the new setting will be removed from the existing setting. The default value is **0**. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { osAccount, BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

async function setKiaFilelist() {
  let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
  let userId: number = await accountManager.getOsAccountLocalId();
  
  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let fileListStr: string =
    '{"kia_filelist":["/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/1.txt",' +
      '"/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/2.txt"],' +
      '"kia_keyword":["key1","key2","key3"],' +
      '"kia_suffix":[".java", ".html", ".cpp", ".docx"],' +
      '"compress_suffix":[".rar", ".zip"],' +
      `"user_id":${userId},` +
      '"kia_update_type":0}';
  guard.setKiaFilelist(fileListStr, (err: BusinessError) => {
    if (err) {
      console.error(`Failed to set the list of KIA file. Code: ${err.code}, message: ${err.message}.`);
    } else {
      console.info(`Succeeded in setting the list of KIA file.`);
    }
  });
}
```

#### setKiaFilelist

setKiaFilelist(filelist: string): Promise<void>

Sets the list of KIA files. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 4.0.0(10)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filelist | string | Yes | Due to [IPC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-rpc-overview) constraints, up to 100 KB of data can be transferred at a time. - **kia_filelist**: list of KIA file absolute paths in the [default path range](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). Related files will be marked as KIA files. - **kia_keyword**: list of controlled file keywords. Files with names containing the specified keywords will be subject to control. - **kia_suffix**: list of controlled file suffixes. Files with names containing the specified suffixes will be subject to control. - **compress_suffix**: list of compressed file suffixes. A compression variant event is reported only when the suffix of a compressed file is in this list. - **user_id**: user ID. Once a user ID is set, the defined list will apply exclusively to the user with this ID. For a user whose ID is not specified here, the default list will be applied. The system preferentially uses a user's dedicated list. If no dedicated list is matched, the default list is used. **user_id** is supported since API version 5.1.1(19). - **kia_update_type**: KIA file update type. When the type is **0**, the new setting will replace the existing setting. When the type is **1**, the new setting will be appended to the existing setting. When the type is **2**, information in the new setting will be removed from the existing setting. The default value is **0**. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { osAccount, BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

async function setKiaFilelist() {
  let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
  let userId: number = await accountManager.getOsAccountLocalId();

  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let fileListStr: string =
    '{"kia_filelist":["/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/1.txt",' +
      '"/data/service/el2/{account_id}/hmdfs/account/files/Docs/Documents/2.txt"],' +
      '"kia_keyword":["key1","key2","key3"],' +
      '"kia_suffix":[".java", ".html", ".cpp", ".docx"],' +
      '"compress_suffix":[".rar", ".zip"],' +
      `"user_id":${userId},` +
      '"kia_update_type":0}';
  guard.setKiaFilelist(fileListStr).then(() => {
    console.info(`Succeeded in setting the list of KIA file.`);
  }).catch((err: BusinessError) => {
    console.error(`Failed to set the list of KIA file. Code: ${err.code}, message: ${err.message}.`);
  });
}
```

#### isKia

isKia(path: string): boolean

Checks whether a file or folder is a KIA.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | File path. The value is a string of up to 4096 characters. |

**Returns**

| Type | Description |
| --- | --- |
| boolean | Boolean value. If the file or folder is a KIA, **true** is returned. Otherwise, **false** is returned. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |
| 1001700103 | Invalid path. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

try {
  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let path: string = '/data/service/el2/account_id/hmdfs/account/files/Docs/Documents/1.txt';
  let isKIA: boolean = guard.isKia(path);
  console.info(`Succeeded in determining whether the file is a KIA file. isKIA: ${isKIA}`);
} catch (e) {
  console.error(`Failed to determine whether the file is a KIA file. Code: ${e.code}, message: ${e.message}.`);
}
```

#### on('kiaCopy')

on(type: 'kiaCopy', callback: Callback<string>): void

Subscribes to KIA file copy events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaCopy'**: KIA file copy event. This parameter is always set to this value. |
| callback | Callback<string> | Yes | Callback used to return the KIA file copy event. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function onKiaCopyCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.on('kiaCopy', onKiaCopyCallback);
} catch (e) {
  console.error(`Failed to listen the kia file copy event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### off('kiaCopy')

off(type: 'kiaCopy', callback?: Callback<string>): void

Unsubscribes from KIA file copy events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaCopy'**: KIA file copy event. This parameter is always set to this value. |
| callback | Callback<string> | No | Callback used to return the result. You can pass the callback used in the **on** API to unregister the corresponding listener. If you do not pass the callback, you will unregister all listeners. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function offKiaCopyCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.off('kiaCopy', offKiaCopyCallback);
} catch (e) {
  console.error(`Failed to cancel listen the KIA file copy event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### on('kiaRename')

on(type: 'kiaRename', callback: Callback<string>): void

Subscribes to KIA file rename events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaRename'**: KIA file rename event. This parameter is always set to this value. |
| callback | Callback<string> | Yes | Callback used to return the KIA file rename event. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function onKiaRenameCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.on('kiaRename', onKiaRenameCallback);
} catch (e) {
  console.error(`Failed to listen the KIA file rename event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### off('kiaRename')

off(type: 'kiaRename', callback?: Callback<string>): void

Unsubscribes from KIA file rename events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaRename'**: KIA file rename event. This parameter is always set to this value. |
| callback | Callback<string> | No | Callback used to return the result. You can pass the callback used in the **on** API to unregister the corresponding listener. If you do not pass the callback, you will unregister all listeners. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function offKiaRenameCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.off('kiaRename', offKiaRenameCallback);
} catch (e) {
  console.error(`Failed to cancel listen the KIA file rename event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### on('kiaCompress')

on(type: 'kiaCompress', callback: Callback<string>): void

Subscribes to KIA file compress events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaCompress'**: KIA file compress event. This parameter is always set to this value. |
| callback | Callback<string> | Yes | Callback used to return the KIA file compress event. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function onKiaCompressCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.on('kiaCompress', onKiaCompressCallback);
} catch (e) {
  console.error(`Failed to listen the KIA file compress event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### off('kiaCompress')

off(type: 'kiaCompress', callback?: Callback<string>): void

Unsubscribes from KIA file compress events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | **'kiaCompress'**: KIA file compress event. This parameter is always set to this value. |
| callback | Callback<string> | No | Callback used to return the result. You can pass the callback used in the **on** API to unregister the corresponding listener. If you do not pass the callback, you will unregister all listeners. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();

function offKiaCompressCallback(eventData: string) {
  console.info(`Succeeded in receiving eventData: ${eventData}.`);
}

try {
  guard.off('kiaCompress', offKiaCompressCallback);
} catch (e) {
  console.error(`Failed to cancel listen the KIA file compress event. Code: ${e.code}, message: ${e.message}.`);
}
```

#### setKiaWatermarkImage

setKiaWatermarkImage(image: Uint8Array, info: string): Promise<void>

Sets a KIA file watermark image. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 5.0.3(15)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| image | Uint8Array | Yes | Watermark image in PNG format. The image file size cannot exceed 375 KB. Passing an empty array will clear the previously set watermark. |
| info | string | Yes | Watermark additional information. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 401 | The parameter check failed. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileIo } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

async function testSetKiaWatermarkImage() {
  let fd: number = -1;
  try {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    let imagePath: string = `/data/service/el2/test_water.png`;
    fd = await guard.openFile(imagePath);
    let stat: fileIo.Stat = fileIo.statSync(fd);
    let buffer: ArrayBuffer = new ArrayBuffer(stat.size);
    fileIo.readSync(fd, buffer);

    let image: Uint8Array = new Uint8Array(buffer);
    let info: string = new Date().toLocaleString();
    guard.setKiaWatermarkImage(image, info).then(() => {
      console.info(`Succeeded in setting the watermark image for KIA file.`);
    }).catch((err: BusinessError) => {
      console.error(`Failed to set the watermark image for KIA file. Code: ${err.code}, message: ${err.message}.`);
    })
  } catch (e) {
    console.error(`testSetKiaWatermarkImage Exception, Code: ${e.code}, message: ${e.message}`);
  } finally {
    if (fd !== -1) {
      fileIo.close(fd);
    }
  }
}
```

#### addUnrestrictedApplicationList

addUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>

Adds apps to the trustlist. Apps in this list are not subject to the network, USB flash drive, Bluetooth, NearLink, Samba client, and Samba server policies delivered by the [updatePolicy](#updatepolicy) API. However, these apps are still subject to printing control. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| appIds | Array<string> | Yes | Trustlist of [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid). |
| userId | number | No | User ID, which is a positive integer. If a user ID is specified, the trustlist of apps applies under the policy for that user ID. If no user ID is specified, the trustlist applies under the default control policy. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700001 | System service error. |
| 1001700101 | Invalid userId. |
| 1001700105 | Invalid appId. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
import { osAccount, BusinessError } from '@kit.BasicServicesKit';
import { bundleManager } from '@kit.AbilityKit';

async function addUnrestrictedApplicationList() {
  try {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
      bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
    let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
    let appId: string = bundleInfo.signatureInfo.appId;
    let appIds: string[] = [appId];

    guard.addUnrestrictedApplicationList(appIds, userId).then(() => {
      console.info(`Succeeded in adding the application from the unrestricted list.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to add the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
    })
  } catch (err) {
    console.error(`Failed to test addUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
  }
}
```

#### removeUnrestrictedApplicationList

removeUnrestrictedApplicationList(appIds: Array<string>, userId?: number): Promise<void>

Deletes an app trustlist. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| appIds | Array<string> | Yes | Trustlist of [app IDs](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/common-problem-of-application#what-is-appid). |
| userId | number | No | User ID, which is a positive integer. If a user ID is specified, the app trustlist under the policy for that user ID is deleted. If no user ID is specified, the trustlist under the default control policy is deleted. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700001 | System service error. |
| 1001700101 | Invalid userId. |
| 1001700105 | Invalid appId. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
import { osAccount, BusinessError } from '@kit.BasicServicesKit';
import { bundleManager } from '@kit.AbilityKit';

async function removeUnrestrictedApplicationList() {
  try {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();
    let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
      bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
    let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
    let appId: string = bundleInfo.signatureInfo.appId;
    let appIds: string[] = [appId];
    guard.removeUnrestrictedApplicationList(appIds, userId).then(() => {
      console.info(`Succeeded in removing the application from the unrestricted list.`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to remove the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
    })
  } catch (err) {
    console.error(`Failed to test removeUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
  }
}
```

#### getUnrestrictedApplicationList

getUnrestrictedApplicationList(userId?: number): Promise<Array<string>>

Obtains an app trustlist. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| userId | number | No | User ID, which is a positive integer. If a user ID is specified, the app trustlist under the policy for that user ID is obtained. If no user ID is specified, the trustlist under the default control policy is obtained. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<Array<string>> | Promise used to return the trustlist of app IDs. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700001 | System service error. |
| 1001700101 | Invalid userId. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
import { osAccount, BusinessError } from '@kit.BasicServicesKit';

async function getUnrestrictedApplicationList() {
  try {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    let accountManager: osAccount.AccountManager = osAccount.getAccountManager();
    let userId: number = await accountManager.getOsAccountLocalId();

    guard.getUnrestrictedApplicationList(userId).then((appIds: string[]) => {
      console.info(`Succeeded in getting the application from the unrestricted list. appIds: ${appIds.toString()}`);
    }).catch((error: BusinessError) => {
      console.error(`Failed to get the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
    })
  } catch (err) {
    console.error(`Failed to test getUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
  }
}
```

#### setHdcAuthenticationKey

setHdcAuthenticationKey(devType: AuthenticateDeviceType, keyType: AuthenticateKeyType, key: Uint8Array): Promise<void>

Sets the [HDC](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc) authentication key used for communication between the upper and lower devices. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| devType | [AuthenticateDeviceType](#authenticatedevicetype) | Yes | Enumerates the device types for HDC authentication. For an upper device, you need to set the private key; for a lower device, you need to set the public key. |
| keyType | [AuthenticateKeyType](#authenticatekeytype) | Yes | Enumerates the key types for HDC authentication. |
| key | Uint8Array | Yes | RSA-3072 key in PEM format. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |
| 1001700001 | System service error. |
| 1001700201 | The HDC status is abnormal. |
| 1001700202 | Failed to save the private key. |
| 1001700203 | Failed to save the public key. |
| 1001700204 | The key type does not match the device type. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';
import { BusinessError } from '@kit.BasicServicesKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let devType: fileGuard.AuthenticateDeviceType = fileGuard.AuthenticateDeviceType.UPPER;
let keyType: fileGuard.AuthenticateKeyType = fileGuard.AuthenticateKeyType.PRIVATE_KEY;
let key: Uint8Array = new Uint8Array([0]);

guard.setHdcAuthenticationKey(devType, keyType, key).then(() => {
  console.info(`Succeeded in setting the HDC authentication key.`);
}).catch((error: BusinessError) => {
  console.error(`Failed to set the HDC authentication key. Code: ${error.code}, message: ${error.message}.`);
})
```

#### onPrintStartup

onPrintStartup(callback: Callback<void>): void

Subscribes to printing service startup events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<void> | Yes | Callback used to listen for printing service startup events. The callback will not be triggered if the printing service already starts. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

function printStartupCallBack() {
  console.info(`Succeeded in listening print-startup.`);
}

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.onPrintStartup(printStartupCallBack);
```

#### offPrintStartup

offPrintStartup(callback?: Callback<void>): void

Unsubscribes from printing service startup events. This API uses an asynchronous callback to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 6.1.1(24)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | Callback<void> | No | Callback used to return the result. You can pass the callback used in the [onPrintStartup](#onprintstartup) API to unregister the corresponding listener. If you do not pass the callback, you will unregister all listeners. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. Applicable versions: 26.0.0+ |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.offPrintStartup();
```

#### getManagedProcessPolicy

getManagedProcessPolicy(): Promise<ManagedProcessPolicy | null>

Obtains the process control policy on the current device. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<[ManagedProcessPolicy](#managedprocesspolicy) \| null> | Promise used to return the process control policy on the current device. If no policy is available, **null** is returned. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.getManagedProcessPolicy().then((policy: fileGuard.ManagedProcessPolicy | null) => {
  if (policy === null) {
    console.info(`The managed process policy is null.`);
    return;
  }
  console.info(`Succeeded in getting the managed process policy. status: ${policy.status}, time: ${policy.time}`);
}).catch((err: BusinessError) => {
  console.error(`Failed to get the managed process policy. Code: ${err.code}, message: ${err.message}.`);
});
```

#### setManagedProcessPolicy

setManagedProcessPolicy(policy: ManagedProcessPolicy): Promise<void>

Sets the process control policy for the current device. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| policy | [ManagedProcessPolicy](#managedprocesspolicy) | Yes | Process control policy. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |
| 1001700106 | Invalid policy. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let policy: fileGuard.ManagedProcessPolicy = {
  status: fileGuard.ManagedProcessStatus.TIME_BASED,
  time: 3000
};
guard.setManagedProcessPolicy(policy).then(() => {
  console.info(`Succeeded in setting the managed process policy.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to set the managed process policy. Code: ${err.code}, message: ${err.message}.`);
});
```

#### getManagedProcessList

getManagedProcessList(): Promise<ManagedProcessInfo[]>

Obtains the process control information list of the current device. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.FILE_GUARD_MANAGER

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| Promise<[ManagedProcessInfo](#managedprocessinfo)[]> | Promise used to return a process control information list. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.getManagedProcessList().then((infos: fileGuard.ManagedProcessInfo[]) => {
  console.info(`Succeeded in getting the managed process list.`);
  infos.forEach((info: fileGuard.ManagedProcessInfo) => {
    console.info(`ManagedProcessInfo pid: ${info.pid}, policy: ${info.policy}.`);
  });
}).catch((err: BusinessError) => {
  console.error(`Failed to get the managed process list. Code: ${err.code}, message: ${err.message}.`);
});
```

#### addManagedProcess

addManagedProcess(processInfo: ManagedProcessInfo): Promise<void>

Adds a process to be controlled. You need to provide the PID and the control policy type (such as **KIA** and **TAG1** through **TAG5**). The process is controlled based on the policy configured by the [updatePolicy](#updatepolicy) API. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| processInfo | [ManagedProcessInfo](#managedprocessinfo) | Yes | Process control information. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |
| 1001700106 | Invalid policy. |

**Example:**

```
import { process } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let processInfo: fileGuard.ManagedProcessInfo = {
  pid: process.pid,
  policy: 'Tag1'
};

guard.addManagedProcess(processInfo).then(() => {
  console.info(`Succeeded in adding the managed process.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to add the managed process. Code: ${err.code}, message: ${err.message}.`);
});
```

#### removeManagedProcess

removeManagedProcess(processInfo: ManagedProcessInfo): Promise<void>

Deletes the control policy of a process. If no policy is specified, all control policies of the process will be deleted. If a control policy is specified, only that control policy of the process will be deleted. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| processInfo | [ManagedProcessInfo](#managedprocessinfo) | Yes | Process control information. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { process } from '@kit.ArkTS';
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let processInfo: fileGuard.ManagedProcessInfo = {
  pid: process.pid
};
guard.removeManagedProcess(processInfo).then(() => {
  console.info(`Succeeded in removing the managed process.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to remove the managed process. Code: ${err.code}, message: ${err.message}.`);
});
```

#### queryTrustedProcessUid

queryTrustedProcessUid(): Promise<Array<number>>

Obtains the list of trusted process UIDs. If the UID of a process falls within this list, the process is allowed to access files marked as KIA. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

**Returns**

| Type | Description |
| --- | --- |
| Promise<Array<number>> | Promise used to return the active list of trusted process UIDs. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
guard.queryTrustedProcessUid().then((uids: number[]) => {
  console.info(`Succeeded in querying trusted process uid list. uids: ${uids.toString()}`);
}).catch((err: BusinessError) => {
  console.error(`Failed to query trusted process uid list. Code: ${err.code}, message: ${err.message}.`);
});
```

#### addTrustedProcessUid

addTrustedProcessUid(uids: Array<number>): Promise<void>

Adds a process UID to the trusted UID list. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uids | Array<number> | Yes | List of process UIDs to be added. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let uids: number[] = [1000, 1001];
guard.addTrustedProcessUid(uids).then(() => {
  console.info(`Succeeded in adding trusted process uid.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to add trusted process uid. Code: ${err.code}, message: ${err.message}.`);
});
```

#### removeTrustedProcessUid

removeTrustedProcessUid(uids: Array<number>): Promise<void>

Removes a process UID from the list of trusted UIDs. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| uids | Array<number> | Yes | List of process UIDs to be deleted. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission denied. |
| 801 | Capability not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let uids: number[] = [1000, 1001];
guard.removeTrustedProcessUid(uids).then(() => {
  console.info(`Succeeded in removing trusted process uid.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to remove trusted process uid. Code: ${err.code}, message: ${err.message}.`);
});
```

#### setKiaFileProtectionMode

setKiaFileProtectionMode(protectionEnabled: boolean): Promise<void>

Sets whether to enable the **FileProtectionMode** feature. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**Required permissions:** ohos.permission.SET_FILE_GUARD_POLICY

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.1

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| protectionEnabled | boolean | Yes | Indicates whether to enable the **FileProtectionMode** feature. The value **true** indicates yes and **false** indicates no. After this feature is enabled, if a KIA file is opened directly through a third-party app that has not been launched, the operation is not restricted by the setting of **kia_file_access_toggle**. The app can directly read the file content. In this case, the window for opening the file has the anti-screenshot function and can display the watermark image configured using [setKiaWatermarkImage](#setkiawatermarkimage). This feature is enabled by default. |

**Returns**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-enterprise-dataguard).

| ID | Error Message |
| --- | --- |
| 201 | Permission verification failed. The application does not have the permission required to call the API. |
| 801 | Capability not supported. Possible causes: 1. The hardware does not support the capability; 2. The chip does not support the capability; 3. A dependent service feature is not supported. |
| 1001700001 | System service error. |

**Example:**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
let protectionEnabled: boolean = true;
guard.setKiaFileProtectionMode(protectionEnabled).then(() => {
  console.info(`Succeeded in setting KIA file protection mode.`);
}).catch((error: BusinessError) => {
  console.error(`Failed to set KIA file protection mode. Code: ${error.code}, message: ${error.message}.`);
});
```

#### isFileGuardSupported

isFileGuardSupported(): boolean

Checks whether a device supports hierarchical file management (**fileGuard**).

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.PCService.FileGuard

**Since:** 26.0.0

**Returns**

| Type | Description |
| --- | --- |
| boolean | Boolean value. If the device supports hierarchical file management, **true** is returned. Otherwise, **false** is returned. |

**Example:**

```
import { fileGuard } from '@kit.EnterpriseDataGuardKit';

try {
  let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
  let isSupported: boolean = guard.isFileGuardSupported();
  console.info(`Succeeded in determining whether the device supports FileGuard. isSupported: ${isSupported}`);
} catch (e) {
  console.error(`Failed to determine whether the device supports FileGuard. Code: ${e.code}, message: ${e.message}.`);
}
```
