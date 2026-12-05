---
title: "Obtaining the Tags of a File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-query-tags
fileName: fileguard-query-tags
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:15"
---
# Obtaining the Tags of a File

#### Use Cases

Enterprise Data Guard Kit allows apps to obtain the tags of a file so HarmonyOS can effectively manage files based on control policies and file tags.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [queryFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#queryfiletag)(path: string, callback: AsyncCallback<[FileTagInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#filetaginfo)>): void | Obtains file tags using a callback. |
| [queryFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#queryfiletag-1)(path: string): Promise<[FileTagInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#filetaginfo)> | Obtains file tags using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [queryFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#queryfiletag) API to obtain file tags.
  - Obtain file tags using a callback.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Obtain file tags and return the result asynchronously using a callback.
     */
    function queryFileTagCallback() {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = '/data/service/el2/test/test1.txt';
      guard.queryFileTag(path, (err: BusinessError, data: fileGuard.FileTagInfo) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to query file tag. Code: ${err.code}, message: ${err.message}.`);
          return;
        }
        hilog.info(DOMAIN, TAG,
          `Succeeded in querying file tag. securityLevel: ${data.securityLevel}, tag: ${data.tag}.`);
      });
    }
    ```
  - Obtain file tags using a promise.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Obtain file tags and return the result asynchronously using a promise.
     */
    function queryFileTagPromise() {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = '/data/service/el2/test/test2.txt';
      guard.queryFileTag(path).then((data: fileGuard.FileTagInfo) => {
        hilog.info(DOMAIN, TAG,
          `Succeeded in querying file tag. securityLevel: ${data.securityLevel}, tag: ${data.tag}.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to query file tag. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
