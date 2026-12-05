---
title: "Adding, Deleting, and Obtaining an App Trustlist"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-unrestricted-app-list
fileName: fileguard-unrestricted-app-list
lang: en
section: "Guides and API references > Guides > System > Security > Enterprise Data Guard Kit > Hierarchical File Management"
updated: "2026-12-02 11:53:21"
---
# Adding, Deleting, and Obtaining an App Trustlist

Since version 6.1.1(24), APIs for adding, deleting, and obtaining the app trustlist are available to support app trustlist maintenance.

#### Use Cases

These APIs can be used to add, delete, and obtain the app trustlist. Apps in this list are not subject to the network, USB flash drive, Bluetooth, NearLink, Samba client, and Samba server policies delivered by the [updatePolicy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#updatepolicy) API. However, these apps are still subject to printing control.

#### API Description

For details about these APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard).

| API | Description |
| --- | --- |
| [addUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#addunrestrictedapplicationlist)(appIds: Array<string>, userId?: number): Promise<void> | Adds an app trustlist using a promise. |
| [removeUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#removeunrestrictedapplicationlist)(appIds: Array<string>, userId?: number): Promise<void> | Deletes an app trustlist using a promise. |
| [getUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getunrestrictedapplicationlist)(userId?: number): Promise<Array<string>> | Obtains the app trustlist using a promise. |

#### Development Procedure

1. Import required modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { bundleManager } from '@kit.AbilityKit';
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [addUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#addunrestrictedapplicationlist) API to add an app trustlist.
  ```
  const TAG: string = 'FileGuard_UnrestrictedApplicationList';
  const DOMAIN: number = 0x0000;
  
  /**
   * Add an app trustlist and return the result asynchronously using a promise.
   * @param accountId: user ID
   */
  async function testAddUnrestrictedApplicationList(accountId: number) {
    try {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let userId: number = accountId;
      let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
      let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
      let appId: string = bundleInfo.signatureInfo.appId;
      let appIds: string[] = [appId];
  
      guard.addUnrestrictedApplicationList(appIds, userId).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in adding the application from the unrestricted list.`);
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to add the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
      })
    } catch (err) {
      hilog.error(DOMAIN, TAG,
        `Failed to test addUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  ```
3. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [getUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getunrestrictedapplicationlist) API to query the app trustlist.
  ```
  const TAG: string = 'FileGuard_UnrestrictedApplicationList';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Obtain the app trustlist and return the result asynchronously using a promise.
   * @param accountId: user ID
   */
  async function testGetUnrestrictedApplicationList(accountId: number) {
    try {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let userId: number = accountId;
  
      guard.getUnrestrictedApplicationList(userId).then((appIds: string[]) => {
        hilog.info(DOMAIN, TAG,
          `Succeeded in getting the application from the unrestricted list. appIds: ${appIds.toString()}`);
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to get the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
      })
    } catch (err) {
      hilog.error(DOMAIN, TAG,
        `Failed to test getUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  ```
4. Initialize the **guard** object of [FileGuard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#fileguard) and call the [removeUnrestrictedApplicationList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#removeunrestrictedapplicationlist) API to delete the app trustlist.
  ```
  const TAG: string = 'FileGuard_UnrestrictedApplicationList';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * Delete the app trustlist and return the result asynchronously using a promise.
   * @param accountId: user ID
   */
  async function testRemoveUnrestrictedApplicationList(accountId: number) {
    try {
      let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
      let userId: number = accountId;
  
      let bundleFlags = bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION |
        bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_SIGNATURE_INFO;
      let bundleInfo: bundleManager.BundleInfo = await bundleManager.getBundleInfoForSelf(bundleFlags);
      let appId: string = bundleInfo.signatureInfo.appId;
      let appIds: string[] = [appId];
  
      guard.removeUnrestrictedApplicationList(appIds, userId).then(() => {
        hilog.info(DOMAIN, TAG, `Succeeded in removing the application from the unrestricted list.`);
      }).catch((error: BusinessError) => {
        hilog.error(DOMAIN, TAG,
          `Failed to remove the application from the unrestricted list. Code: ${error.code}, message: ${error.message}.`);
      })
    } catch (err) {
      hilog.error(DOMAIN, TAG,
        `Failed to test removeUnrestrictedApplicationList. Code: ${err.code}, message: ${err.message}.`);
    }
  }
  ```
