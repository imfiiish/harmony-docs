---
title: "Adaptation Process"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/adaptation-process
fileName: adaptation-process
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade"
updated: "2026-12-02 11:51:37"
---
# Adaptation Process

The adaptation process includes adaptation preparation, application adaptation, developer verification, application release, and end-to-end (E2E) verification.

**Figure 1** Adaptation process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/lt44Y4EyShqJeTKHSHrPyA/en-us_image_0000002800109662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=8264BD546E65C10AFF94F20CF886E5B0147ED1EFCE29A7F2A9FC52657D1AEA02)

#### Adaptation Preparation

During adaptation preparation, you need to analyze the data scope and differences between the APK application in HarmonyOS and the HarmonyOS application in HarmonyOS NEXT.

Before development, the device must be upgraded to HarmonyOS NEXT Developer Preview1 or a later version through OTA.

#### Application Adaptation

In application adaptation, you need to implement **BackupExtensionAbility** in the code of the HarmonyOS application so that the application can be connected to the backup and restore framework to convert and migrate application data. For more adaptation guidance, see [Guidelines on Application Data Migration and Adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-data-migration-adaptation).

All the required data must be converted and migrated before the execution of **BackupExtensionAbility** is complete, after which the backup and restore framework clears the backup and restore directory.

After that, the HarmonyOS application accesses the HarmonyOS application sandbox to obtain application data.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ea/v3/sUyrMxTtQNixmZzPFPn3ag/en-us_image_0000002828549555.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=976F52C2D6813E475A822982981B94713D742747246CA0520EC4234B73006EAC)

The following table lists the backup and restore directories.

| Backup and restoration directory |
| --- |
| /data/storage/el1/base/.backup/restore/{APK package name}/de/ |
| /data/storage/el2/base/.backup/restore/{APK package name}/ce/ |
| /data/storage/el2/base/.backup/restore/{APK package name}/A/data/ |
| /data/storage/el2/base/.backup/restore/{APK package name}/A/obb/ |

For details about the HarmonyOS app sandbox directory, please refer to [Application Sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory).

#### Developer Self-verification

After completing application adaptation, you need to verify the result of HarmonyOS application data migration and adaptation. For more information about self-verification, please refer to [Developer Self-verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/self-verification).

To obtain the migration debugging tool required for developer verification, perform the following steps:

- For HarmonyOS NEXT Developer Beta1 and later versions, industry partners can submit a service ticket on the [IssueReporter platform](https://issuereporter.developer.huawei.com/my-created) to Huawei technical support to apply for the migration debugging tool to simulate data migration verification. Independent developers can submit a service ticket online via [Developer Support](https://developer.huawei.com/consumer/en/support/).
- For versions earlier than HarmonyOS NEXT Developer Beta1, you can use the preset migration debugging tool to simulate data migration verification.

#### Application release

After adaption to HarmonyOS, the application has to be released to HUAWEI AppGallery for E2E verification. For details about how to release a HarmonyOS app, please refer to [Releasing an App (APP)](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-releaseharmony-0000001933963166).

To release a HarmonyOS application, you need to configure the mapping between the HarmonyOS application and the APK.

#### E2E Verification

After the HarmonyOS application is released to HUAWEI AppGallery, Huawei technical support personnel will push the rollback version to you. If the device is running HarmonyOS NEXT, you need to roll back the device to HarmonyOS and use the APK application to generate data in HarmonyOS. After the application data is prepared, upgrade the device to HarmonyOS NEXT provided by HUAWEI in OTA mode. Check whether the HarmonyOS application in HarmonyOS NEXT successfully inherits the data of the original APK application.
