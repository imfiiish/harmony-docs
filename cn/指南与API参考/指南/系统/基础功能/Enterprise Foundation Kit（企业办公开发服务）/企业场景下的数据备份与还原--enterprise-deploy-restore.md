---
title: "企业场景下的数据备份与还原"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/enterprise-deploy-restore
fileName: enterprise-deploy-restore
lang: cn
section: "指南与API参考 > 指南 > 系统 > 基础功能 > Enterprise Foundation Kit（企业办公开发服务）"
updated: "2026-11-30 07:14:09"
---
# 企业场景下的数据备份与还原

从API版本26.0.1开始，新增企业批量部署还原能力。

该能力提供查询待备份用户数据大小、用户数据备份、用户数据还原、查询可备份应用列表、查询待备份应用沙箱数据大小、备份应用沙箱数据、还原应用沙箱数据以及取消备份还原操作的功能，支持企业普通应用和企业MDM应用完成应用沙箱数据和用户数据的备份与还原。

#### 场景介绍

支持企业场景的应用沙箱数据和用户数据的备份或还原。

#### 接口说明

详细接口说明可参考[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation)。

| 接口名 | 描述 |
| --- | --- |
| [getUserBackupDataSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getuserbackupdatasize)(): Promise<number> | 获取待备份用户的数据量大小。使用Promise异步回调。 |
| [backupUserData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#backupuserdata)(dest: string, progressCallback: [BackupRestoreProgressCallback](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#backuprestoreprogresscallback)): Promise<void> | 备份用户数据，使用Promise异步回调。 |
| [restoreUserData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#restoreuserdata)(src: string, progressCallback: BackupRestoreProgressCallback, options?: [RestoreUserDataOptions](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#restoreuserdataoptions)): Promise<void> | 还原用户数据，使用Promise异步回调。 |
| [getAllowedBackupAndRestoreBundleList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getallowedbackupandrestorebundlelist)(): Promise<[BundleInfo](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#bundleinfo)[]> | 获取可备份或还原的应用信息列表，使用Promise异步回调。 |
| [getBundlesBackupDataSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getbundlesbackupdatasize)(bundleList: string[]): Promise<number> | 获取待备份的应用沙箱数据量大小，使用Promise异步回调。 |
| [backupBundles](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#backupbundles)(bundleList: string[], dest: string, progressCallback: BackupRestoreProgressCallback): Promise<void> | 备份应用沙箱数据，使用Promise异步回调。 |
| [restoreBundles](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#restorebundles)(bundleList: string[], src: string, progressCallback: BackupRestoreProgressCallback): Promise<void> | 还原应用沙箱数据，使用Promise异步回调。 |
| [cancelBackupRestore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#cancelbackuprestore)(): Promise<void> | 取消备份或还原操作，使用Promise异步回调。 |

#### 申请权限

在申请权限前，请保证符合[权限使用的基本原则](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-permission-mgmt-overview#权限使用的基本原则)。并且在工程模块对应的[module.json5配置文件](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file)中requestPermissions标签下声明所需的权限。申请权限ohos.permission.ENTERPRISE_MANAGE_BACKUP，该能力受限开放，仅支持企业普通应用和企业MDM应用接入。

示例：

```
{
  "requestPermissions": [
    {
      "name": "ohos.permission.ENTERPRISE_MANAGE_BACKUP"
    }
  ]
}
```

#### 开发步骤

1. 导入模块。
  ```
  import { enterpriseDeployRestore } from '@kit.EnterpriseFoundationKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common } from '@kit.AbilityKit';
  import { fileIo } from '@kit.CoreFileKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 在待备份设备，调用接口[backupUserData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#backupuserdata)，备份用户数据。
  用户数据备份内容不包含“图片”目录中的“图库”，如果需要备份“图库”里的数据，需要通过备份应用沙箱数据接口实现。
3. 在待备份设备，调用接口[getAllowedBackupAndRestoreBundleList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getallowedbackupandrestorebundlelist)，获取可备份或还原的应用信息列表。
4. 在待备份设备，调用接口[getBundlesBackupDataSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getbundlesbackupdatasize)，获取待备份的应用沙箱数据量大小。
5. 在待备份设备，调用接口[backupBundles](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#backupbundles)，备份指定应用的沙箱数据。指定应用沙箱数据的备份路径清单:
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
6. 在待还原设备，调用接口[restoreUserData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#restoreuserdata)，将备份的用户数据还原到该设备。
  用户数据还原内容不包含“图片”目录中的“图库”，如果需要还原“图库”里的数据，需要通过还原应用沙箱数据接口实现。
7. 在待还原设备，调用接口[restoreBundles](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#restorebundles)，将备份的应用沙箱数据还原到该设备。
8. 在备份或还原操作过程中，调用接口[cancelBackupRestore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#cancelbackuprestore)，可以取消当前的备份或还原操作。
9. 在待备份设备，调用接口[getUserBackupDataSize](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/enterprise-foundation#getuserbackupdatasize)，获取待备份的用户数据量大小。
