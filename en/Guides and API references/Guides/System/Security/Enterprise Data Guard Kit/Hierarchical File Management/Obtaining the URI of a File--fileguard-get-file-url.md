---
title: "Obtaining the URI of a File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-get-file-url
fileName: fileguard-get-file-url
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:17"
---
# Obtaining the URI of a File

#### Use Cases

Enterprise Data Guard Kit allows apps to obtain file path information in the [personal data directory of a user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataguard-introduction#access-restriction). A file path can be directly opened by an app to determine whether it is a KIA file.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [getFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getfileuri)(path: string, callback: AsyncCallback<[FilePathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#filepathinfo)>): void | Obtains file path information using a callback. |
| [getFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getfileuri-1)(path: string): Promise<[FilePathInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#filepathinfo)> | Obtains file path information using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [getFileUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getfileuri) API to obtain a file URI.
  - Obtain a file URI using a callback.
    ```
    const TAG: string = 'FileGuard_FileUri';
    const DOMAIN: number = 0x0000;
    
    /**
     * Obtain a file URI and return the result asynchronously using a callback.
     * @param accountId: user ID
     */
    function getFileUriCallBack(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/aaa.txt`;
      guard.getFileUri(path, (err: BusinessError, data: fileGuard.FilePathInfo) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to get file uri. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in getting file uri. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
        }
      });
    }
    ```
  - Obtain a file URI using a promise.
    ```
    const TAG: string = 'FileGuard_FileUri';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Obtain a file URI and return the result asynchronously using a promise.
     * @param accountId: user ID
     */
    function getFileUriPromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/bbb.txt`;
      guard.getFileUri(path).then((data: fileGuard.FilePathInfo) => {
        hilog.info(DOMAIN, TAG,
          `Succeeded in getting the uri of file. absolutePath: ${data.absolutePath}, uri: ${data.uri}.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to get the uri of file. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
