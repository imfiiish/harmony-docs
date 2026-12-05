---
title: "Adaptation Guide for Application Clone"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-clone
fileName: app-file-clone
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore"
updated: "2026-12-02 11:50:54"
---
# Adaptation Guide for Application Clone

#### Introduction

During device replacement, users need to back up the data from one device and send the data to another device for restoration, implementing cross-device data migration. In this case, the clone tool is required. To integrate the clone tool, your app needs to implement the backup and restoration API [BackupExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-backupextensionability#backupextensionability). Implement data backup in onBackup and data restoration in onRestore. If **BackupExtensionAbility** is not implemented for the application, the cloning process only migrates the application from the old device without migrating the application data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/yHy4c5GJS8GYdnf8ROQhtw/en-us_image_0000002800109660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=6795CC3ACB3C144F91DEA73BF094F2DBB951F69D6F04F8AAE5E53BA531A42049)

#### Constraints

When you clone and debug an application, the application must be installed on both the old and new devices. Otherwise, the system will consider the application as a malicious app, and the clone will fail.

#### Adaptation Guide

Since API version 12, third-party applications only need to access the backup and restoration capability. For details, see [Accessing Backup and Restore](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-backup-extension).
