---
title: "Setting the KIA File List"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-kia-file-list
fileName: fileguard-kia-file-list
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:21"
---
# Setting the KIA File List

#### Use Cases

Enterprise Data Guard Kit allows apps to set a KIA file list so HarmonyOS can effectively manage files in the list based on control policies.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [setKiaFilelist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setkiafilelist)(filelist: string, callback: AsyncCallback<void>): void | Sets the KIA file list using a callback. |
| [setKiaFilelist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setkiafilelist-1)(filelist: string): Promise<void> | Sets the KIA file list using a promise. |
| [isKia](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#iskia)(path: string): boolean | Checks whether a file or folder is a KIA. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [setKiaFilelist](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setkiafilelist) API to convert the KIA file list into the string type and set the KIA file list in either of the following ways:
  - Set the KIA file list using a callback.
    ```
    const TAG: string = 'FileGuard_KIAFileList';
    const DOMAIN: number = 0x0000;
    
    /**
     * Set the KIA file list and return the result asynchronously using a callback.
     * @param accountId: user ID
     */
    function setKiaFilelistCallback(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let fileListStr: string =
        `{"kia_filelist":["/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/3.txt",` +
          `"/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/4.txt"],` +
          `"kia_keyword":["key1","key2","key3"],` +
          `"kia_suffix":[".java", ".html", ".cpp", ".docx"],` +
          `"compress_suffix":[".rar", ".zip"],` +
          `"user_id":${accountId},` +
          `"kia_update_type":1}`;
      guard.setKiaFilelist(fileListStr, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to set the list of KIA file. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in setting the list of KIA file.`);
        }
      });
    }
    ```
  - Set the KIA file list using a promise.
    ```
    const TAG: string = 'FileGuard_KIAFileList';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Set the KIA file list and return the result asynchronously using a promise.
     * @param accountId: user ID
     */
    function setKiaFilelistPromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let fileListStr: string =
        `{"kia_filelist":["/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/1.txt",` +
          `"/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/2.txt"],` +
          `"kia_keyword":["key1","key2","key3"],` +
          `"kia_suffix":[".java", ".html"],` +
          `"compress_suffix":[".rar"],` +
          `"user_id":${accountId},` +
          `"kia_update_type":0}`;
      guard.setKiaFilelist(fileListStr).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in setting the list of KIA file.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to set the list of KIA file. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [isKia](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#iskia) API to check whether the file or folder is KIA.
  ```
  const TAG: string = 'FileGuard_KIAFileList';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Whether the file is a KIA file.
   * @param accountId: user ID
   */
  function isKia(accountId: number) {
    try {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/1.txt`;
      let isKiaResult: boolean = guard.isKia(path);
      hilog.info(DOMAIN, TAG, `Succeeded in determining whether the file is a KIA file. isKia: ${isKiaResult}`);
    } catch (e) {
      hilog.error(DOMAIN, TAG,
        `Failed to determine whether the file is a KIA file. Code: ${e.code}, message: ${e.message}.`);
    }
  }
  ```
