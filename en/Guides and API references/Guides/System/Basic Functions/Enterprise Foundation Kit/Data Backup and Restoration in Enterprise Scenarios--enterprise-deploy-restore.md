---
title: "Data Backup and Restoration in Enterprise Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprise-deploy-restore
fileName: enterprise-deploy-restore
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Enterprise Foundation Kit"
updated: "2026-12-02 11:52:45"
---
# Data Backup and Restoration in Enterprise Scenarios

Starting from API version 26.0.1, the capability of batch enterprise data deployment and restoration is available.

This capability allows you to query the size of user data to be backed up, back up and restore user data, query the list of apps for which data can be backed up, query the size of app sandbox data to be backed up, back up and restore app sandbox data, and cancel backup and restoration operations. It supports common enterprise apps and enterprise MDM apps to back up and restore app sandbox data and user data.

#### Use Cases

App sandbox data and user data can be backed up or restored in enterprise scenarios.

#### API Description

For details about the APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation).

| API | Description |
| --- | --- |
| [getUserBackupDataSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getuserbackupdatasize)(): Promise<number> | Obtains the size of the user data to be backed up. This API uses a promise to return the result. |
| [backupUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#backupuserdata)(dest: string, progressCallback: [BackupRestoreProgressCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#backuprestoreprogresscallback)): Promise<void> | Backs up user data. This API uses a promise to return the result. |
| [restoreUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#restoreuserdata)(src: string, progressCallback: BackupRestoreProgressCallback, options?: [RestoreUserDataOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#restoreuserdataoptions)): Promise<void> | Restores user data. This API uses a promise to return the result. |
| [getAllowedBackupAndRestoreBundleList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getallowedbackupandrestorebundlelist)(): Promise<[BundleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#bundleinfo)[]> | Obtains the list of apps whose data can be backed up or restored. This API uses a promise to return the result. |
| [getBundlesBackupDataSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getbundlesbackupdatasize)(bundleList: string[]): Promise<number> | Obtains the size of the app sandbox data to be backed up. This API uses a promise to return the result. |
| [backupBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#backupbundles)(bundleList: string[], dest: string, progressCallback: BackupRestoreProgressCallback): Promise<void> | Backs up app sandbox data. This API uses a promise to return the result. |
| [restoreBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#restorebundles)(bundleList: string[], src: string, progressCallback: BackupRestoreProgressCallback): Promise<void> | Restores app sandbox data. This API uses a promise to return the result. |
| [cancelBackupRestore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#cancelbackuprestore)(): Promise<void> | Cancels the backup or restoration operation. This API uses a promise to return the result. |

#### Requesting Permissions

Before requesting permissions, ensure that the [basic principles for using permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-mgmt-overview#basic-principles-for-using-permissions) are met. Then, declare required permissions under **requestPermissions** in the [module.json5 configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module of the project. Request the **ohos.permission.ENTERPRISE_MANAGE_BACKUP** permission. This capability is available only to common enterprise apps and enterprise MDM apps with this permission.

Example:

```
{
  "requestPermissions": [
    {
      "name": "ohos.permission.ENTERPRISE_MANAGE_BACKUP"
    }
  ]
}
```

#### Development Procedure

1. Import the required modules.
  ```
  import { enterpriseDeployRestore } from '@kit.EnterpriseFoundationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { fileIo as fs } from '@kit.CoreFileKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. Call [backupUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#backupuserdata) on the source device to back up the user data.
  The user data to be backed up does not include Gallery data stored in the image directory. To back up Gallery data, you need to use the API for backing up app sandbox data.
3. Call [getAllowedBackupAndRestoreBundleList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getallowedbackupandrestorebundlelist) on the source device to obtain the list of apps whose data can be backed up or restored.
4. Call [getBundlesBackupDataSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getbundlesbackupdatasize) on the source device to obtain the size of the app sandbox data to be backed up.
5. Call [backupBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#backupbundles) on the source device to back up the sandbox data of specified apps. List of paths for app sandbox data backup:
  ```
  "data/storage/el1/database/",
  "data/storage/el1/base/files/",
  "data/storage/el1/base/preferences/",
  "data/storage/el1/base/haps/*/files/",
  "data/storage/el1/base/haps/*/preferences/",
  "data/storage/el2/database/",
  "data/storage/el2/base/files/",
  "data/storage/el2/base/preferences/",
  "data/storage/el2/base/haps/*/files/",
  "data/storage/el2/base/haps/*/preferences/",
  "data/storage/el2/distributedfiles/",
  "data/storage/el5/database/",
  "data/storage/el5/base/files/",
  "data/storage/el5/base/preferences/",
  "data/storage/el5/base/haps/*/files/",
  "data/storage/el5/base/haps/*/preferences/"
  ```
6. Call [restoreUserData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#restoreuserdata) on the target device to restore the user data from the backup.
  The user data to be restored does not include Gallery data stored in the image directory. To restore Gallery data, you need to use the API for restoring app sandbox data.
7. Call [restoreBundles](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#restorebundles) on the target device to restore the app sandbox data from the backup.
8. During the backup or restoration, call [cancelBackupRestore](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#cancelbackuprestore) to cancel the current backup or restoration operation.
9. Call [getUserBackupDataSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprise-foundation#getuserbackupdatasize) on the source device to obtain the size of the user data to be backed up.
