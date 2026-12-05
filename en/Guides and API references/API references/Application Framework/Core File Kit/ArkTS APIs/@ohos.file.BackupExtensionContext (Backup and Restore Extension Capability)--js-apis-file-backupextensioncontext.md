---
title: "@ohos.file.BackupExtensionContext (Backup and Restore Extension Capability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-backupextensioncontext
fileName: js-apis-file-backupextensioncontext
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > ArkTS APIs"
updated: "2026-12-02 11:55:57"
---
# @ohos.file.BackupExtensionContext (Backup and Restore Extension Capability)

**BackupExtensionContext** represents the context of **BackupExtensionAbility** and inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). It is used to obtain the temporary directory during backup and restore.

The BackupExtensionContext module provides the capability to access the resources of a specific BackupExtensionAbility. When an application implements the backup and restore extension capability, it can use this context to obtain the temporary directory corresponding to el1 (device-level encryption zone) or el2 (user-level encryption zone), which is used to temporarily save the data to be backed up or read the data to be restored. This simplifies the development of the backup and restore extension capability and isolates temporary data by data security level. For an extended BackupExtensionAbility, you can directly use BackupExtensionContext as the context, or define a type that inherits from BackupExtensionContext as the context.

- The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { BackupExtensionContext } from '@kit.CoreFileKit';
```

#### BackupExtensionContext

#### Properties

**System capability**: SystemCapability.FileManagement.StorageService.Backup

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| backupDir | string | Yes | No | Temporary directory used for backup or restore. This directory cannot be used for other purposes. Currently, only the **el1** and **el2** directories are supported. If other directories are used, null is returned. |

#### When to Use

**BackupExtensionContext** is used to obtain a temporary directory for backup or restore.

**Example**

```
import { BackupExtensionAbility } from '@kit.CoreFileKit';
import { contextConstant } from '@kit.AbilityKit';

export default class MyBackupExtAbility extends BackupExtensionAbility {
    async onBackup() {
        console.info('onBackup begin');
        // Set the encryption area to el1 (device-level encryption area).
        this.context.area = contextConstant.AreaMode.EL1;
        // Obtain the sandbox path through this.context.backupDir.
        let dir = this.context.backupDir;
        console.info(`onBackup el1 dir: ${dir}`);
        this.context.area = contextConstant.AreaMode.EL2;
        dir = this.context.backupDir;
        console.info(`onBackup el2 dir: ${dir}`);
        console.info('onBackup end');
    }

    async onRestore() {
        console.info('onRestore begin');
        // Set the encryption area to el1 (device-level encryption area).
        this.context.area = contextConstant.AreaMode.EL1;
        // Obtain the sandbox path through this.context.backupDir.
        let dir = this.context.backupDir;
        console.info(`onRestore el1 dir: ${dir}`);
        this.context.area = contextConstant.AreaMode.EL2;
        dir = this.context.backupDir;
        console.info(`onRestore el2 dir: ${dir}`);
        console.info('onRestore end');
    }
}
```
