---
title: "Setting Tags for a File"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-set-tags
fileName: fileguard-set-tags
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:12"
---
# Setting Tags for a File

#### Use Cases

Enterprise Data Guard Kit allows apps to set tags for a file to facilitate identification and classification of files.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [setFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfiletag)(path: string, level: [SecurityLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#securitylevel), tag: string, callback: AsyncCallback<void>): void | Sets file tags using a callback. |
| [setFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfiletag-1)(path: string, level: [SecurityLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#securitylevel), tag: string): Promise<void> | Sets file tags using a promise. |
| [setFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfilecustomtag)(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void | Sets custom tags for a file using a callback. |
| [setFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfilecustomtag-1)(path: string, tagList: Array<string>): Promise<void> | Sets custom tags for a file using a promise. |
| [unsetFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#unsetfilecustomtag)(path: string, tagList: Array<string>, callback: AsyncCallback<void>): void | Cancels custom tags for a file using a callback. |
| [unsetFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#unsetfilecustomtag-1)(path: string, tagList: Array<string>): Promise<void> | Cancels custom tags for a file using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [setFileTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfiletag) API to set file tags.
  - Set file tags using a callback.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    /**
     * Set file tags and return the result asynchronously using a callback.
     */
    function setFileTagCallback() {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = '/data/service/el2/test/test1.txt';
      let tag: string = 'test1';
      guard.setFileTag(path, fileGuard.SecurityLevel.EXTERNAL, tag, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to set file tag. Code: ${err.code}, message: ${err.message}.`);
          return;
        }
        hilog.info(DOMAIN, TAG, `Succeeded in setting file tag.`);
      });
    }
    ```
  - Set file tags using a promise.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Set file tags and return the result asynchronously using a promise.
     */
    function setFileTagPromise() {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = '/data/service/el2/test/test2.txt';
      let tag: string = 'test2';
      guard.setFileTag(path, fileGuard.SecurityLevel.EXTERNAL, tag).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in setting file tag.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to set file tag. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [setFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#setfilecustomtag) API to customize file tags.
  - Customize file tags using a callback.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Customize file tags and return the result asynchronously using a callback.
     * @param accountId: user ID
     */
    function setFileCustomTagCallback(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/test1.txt`;
      let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
      guard.setFileCustomTag(path, tagList, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to set file custom tag. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in setting file custom tag.`);
        }
      });
    }
    ```
  - Customize file tags using a promise.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Customize file tags and return the result asynchronously using a promise.
     * @param accountId: user ID
     */
    function setFileCustomTagPromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/test2.txt`;
      let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
      guard.setFileCustomTag(path, tagList).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in setting file custom tag.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to set file custom tag. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
4. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [unsetFileCustomTag](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#unsetfilecustomtag) API to unset customized file tags.
  - Unset customized file tags using a callback.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Unset customized file tags and return the result asynchronously using a callback.
     * @param accountId: user ID
     */
    function unsetFileCustomTagCallback(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/test1.txt`;
      let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
      guard.unsetFileCustomTag(path, tagList, (err: BusinessError) => {
        if (err) {
          hilog.error(DOMAIN, TAG, `Failed to unset file custom tag. Code: ${err.code}, message: ${err.message}.`);
        } else {
          hilog.info(DOMAIN, TAG, `Succeeded in unsetting file custom tag.`);
        }
      });
    }
    ```
  - Unset customized file tags using a promise.
    ```
    const TAG: string = 'FileGuard_FileTag';
    const DOMAIN: number = 0x0000;
    
    // ...
    /**
     * Unset customized file tags and return the result asynchronously using a promise.
     * @param accountId: user ID
     */
    function unsetFileCustomTagPromise(accountId: number) {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let path: string = `/data/service/el2/${accountId}/hmdfs/account/files/Docs/Documents/test2.txt`;
      let tagList: string[] = ['sensitive', 'confidential', 'public', 'general', 'special'];
      guard.unsetFileCustomTag(path, tagList).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in unsetting file custom tag.`);
      }).catch((err: BusinessError) => {
        hilog.error(DOMAIN, TAG, `Failed to unset file custom tag. Code: ${err.code}, message: ${err.message}.`);
      });
    }
    ```
