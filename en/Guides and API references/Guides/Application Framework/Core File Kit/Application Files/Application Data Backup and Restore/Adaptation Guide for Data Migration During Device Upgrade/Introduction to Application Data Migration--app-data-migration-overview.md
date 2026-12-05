---
title: "Introduction to Application Data Migration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-data-migration-overview
fileName: app-data-migration-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade"
updated: "2026-12-02 11:51:29"
---
# Introduction to Application Data Migration

#### Usage scenario

When a device is upgraded from HarmonyOS 3.1 Release API 9 or earlier (HarmonyOS for short) to HarmonyOS NEXT Developer Preview1 or later (HarmonyOS NEXT for short), the APK applications running on HarmonyOS must be switched to the HarmonyOS applications in HarmonyOS NEXT after a system upgrade. Some data of the APK applications can be accessed by the HarmonyOS applications only after it is converted and migrated to the specified storage path. HarmonyOS NEXT provides a data migration framework and a backup and restore framework to enable developers to migrate and convert application data. After the APK is switched to a HarmonyOS app, the data that is compatible with the HarmonyOS app in the original APK can be inherited.

As shown in the following figure, the data required by the application includes the data in the cloud server, data in the local application sandbox, and data in the local public media library. To ensure that the application data can be inherited, the cloud data definition must be compatible with APK applications and HarmonyOS applications so that data of the same account can be identified after the system upgrade.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b3/v3/yjo7v90yQfeanYfVaaHZaQ/en-us_image_0000002828549553.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=7386E3FD5C93D2854329011346336F8EBB5A7F83E5FE247FA6356DF76AB7ED18)

#### Data Migration Mechanism

#### Application Sandbox Data Migration

After a device is upgraded from HarmonyOS to HarmonyOS NEXT, the APK application sandbox data is migrated to the intermediate directory. For application sandbox data, HarmonyOS NEXT provides a data migration framework to schedule application data migration tasks in a unified manner.

An application data migration task involves application installation, data migration, and data restoration.

1. **Application installation:**
  1. The data migration framework sends HarmonyOS application download and installation requests to HUAWEI AppGallery.
  2. The HarmonyOS application is downloaded from HUAWEI AppGallery and installed.
2. **Data migration:**
  After the HarmonyOS application is installed, the data migration framework migrates the application sandbox data from the intermediate directory to the backup and restore directory.
3. **Data restoration:**
  1. After the application data is migrated to the backup and restore directory, the data migration framework sends an application data restoration request to the backup and restore framework.
  2. The backup and restore framework starts the BackupExtensionAbility independent process of the application to restore application data.
  3. The application calls BackupExtensionAbility to load APK application data from the backup and restore directory, process the data, and save the processed data to the HarmonyOS application sandbox for restoration.
  4. After the application data is restored, the backup and restore framework clears the backup and restore directory.

After that, the HarmonyOS application accesses the HarmonyOS application sandbox to obtain application data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/px1rlNt9QkKkeAavsqaaUQ/en-us_image_0000002828669481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=8BF546FD19E1DA19BA2DE104B04BD36B31964BD1F4C7CA0517E364FADEB156E2)

#### Data Migration Mechanism in the Public Media Library

Data in the public media library will be migrated and inherited after devices are upgraded from HarmonyOS to HarmonyOS NEXT. Applications can access data in the public media library using the APIs provided by HarmonyOS NEXT. For details about how to use the media library, see [Media Library Kit Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/yg9yKY2TSIG20QQajWSDZA/en-us_image_0000002800269598.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=0249CDA4E93D54A0A2CDCB3CA653C440D414BECCE4D5493CE0F8ABCE5982B1F2)
