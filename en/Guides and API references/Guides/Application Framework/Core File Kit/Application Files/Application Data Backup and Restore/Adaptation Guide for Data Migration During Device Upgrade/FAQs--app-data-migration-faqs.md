---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-data-migration-faqs
fileName: app-data-migration-faqs
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade"
updated: "2026-12-02 11:51:57"
---
# FAQs

#### Application Data Migration Is Suspended

**Symptom 1**

On the data loading page, application data migration is suspended.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/UF7wwtISRYC4yHYwBWOTkA/en-us_image_0000002800109672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=4EE828E89D26418DBEDC1F1A848A4BB82248FD0C15C0B8BCD33A35E527FB56DD)

**Possible Causes**

Network access is required during application data migration. However, the network of the current device is unavailable. As a result, data migration is suspended.

**Solution**

Touch **Load data later**, and the home screen is displayed. Connect to an available network, and the application data migration resumes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/65/v3/yVblPwSaSH-hMuZu_y5N4w/en-us_image_0000002828549565.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=BB9E5309A68CDAF5FF33A5B4D419F404FAD5992D6C66DF26BEF5FD226EDC4227)

**Problem 2**

If the application data migration is not complete after you access the home screen, you can enter the application loading page via the notification panel to view the progress.

On the application loading page, application data migration is suspended.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/DnfkmJxqSlalOLlOJALbmA/en-us_image_0000002828669493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=795CFC12E663A378ED48A3572A76EC93F0B937EBC1AD648A3EEEB9AB1700E5FE)

**Possible Causes**

Network access is required during application data migration. However, the network of the current device is unavailable. As a result, data migration is suspended.

**Solution**

Touch **Load data later**, and the home screen is displayed. Connect to an available network, and the application data migration resumes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/S5lNeSO-RvyAIfYPEUO5lg/en-us_image_0000002800269610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4682857819C28F9B4B57E36676C9E1C666E05829B69E63B27B24B531529468F)

#### Application Data Migration Fails After 15-Minute Execution

**Issues**

Application data migration fails after it has been executed for 15 minutes.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/87/v3/I95uOQGCQ5W7LGNLumvipA/en-us_image_0000002828669491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=0340ACF2EC552C7804133A955E8E30A5962A71A83047B80514DB936D452E1B6F)

**Possible Causes**

The maximum data migration duration of a single application is set to 15 minutes. The data migration task fails if it takes more than 15 minutes.

**Solution**

Optimize the code implementation of **BackupExtensionAbility** to complete application data migration within 15 minutes.

Applications that have been connected to the data migration framework can be used only after data migration is complete. Application data can be migrated as quickly as possible to improve user experience.

#### The migration start button cannot be clicked.

**Issues**

On the migration debugging screen, the migration start button cannot be enabled after the app package name is entered.

**Possible Causes**

The version of the migration debugging tool is earlier than 6.0.0.190.

**Solution**

Apply for the latest version of the migration debugging tool. For details, see "Migration Debugging" in [Developer Self-Verification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/adaptation-process#developer-self-verification).
