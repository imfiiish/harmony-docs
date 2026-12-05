---
title: "Application Data Backup and Restore Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-backup-overview
fileName: app-file-backup-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore"
updated: "2026-12-02 11:50:14"
---
# Application Data Backup and Restore Overview

Application data, such as the configuration and service data, is generated when an application is used. To prevent user data from being lost due to operations such as app updates and migration, the app needs to integrate data backup and restoration.

Before development, you need to understand the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) component.

Derived from ExtensionAbility in the stage model, BackupExtensionAbility provides the capabilities of backing up and restoring application data. It is an extended component without the UI. It runs when a backup or restore task starts and exits when the task is complete.

Application data backup and restore can be implemented in either of the following ways:

- Accessing backup and restore: All applications can access the data backup and restore framework. The application that has accessed the framework can customize the backup and restore behavior, including whether to enable backup and restore and specifying the data to be backed up, in a profile.

An app itself cannot trigger data backup and restore; it can only configure backup and restore. Data backup and restore are triggered in [application clone](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-clone) and [application data migration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-data-migration-overview). An app only needs to support data backup and restore. For details about how to verify the integration, see [Verification Guide for App Data Backup and Restore](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-backup-dataclone).

- Triggering backup and restore (for system applications only)
