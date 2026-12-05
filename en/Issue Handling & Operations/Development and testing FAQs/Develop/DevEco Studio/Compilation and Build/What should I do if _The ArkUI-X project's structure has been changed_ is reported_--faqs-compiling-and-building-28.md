---
title: "What should I do if 'The ArkUI-X project's structure has been changed' is reported?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-28
fileName: faqs-compiling-and-building-28
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:33"
---
# What should I do if "The ArkUI-X project's structure has been changed" is reported?

**Symptom**

When DevEco Studio 4.0.0.700 or later version is used to synchronize or build a historical ArkUI-X project, "ERROR: The ArkUI-X project's structure has been changed. Migrate and adapt the project as instructed in FAQs." is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/a1R52H-oRZ6ZGB8x1DPN8Q/en-us_image_0000002194158592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE8449681C79A32257EBBB653CF398AD6F95F1E4CF8CBC30569D401CFAB0AF63)

**Solution**

In the ArkUI-X project template of an earlier version, the ArkUI-X project identifier (**"crossplatform": true**) is configured in the **build-profile.json5** file in the project directory, while in DevEco Studio 4.0.0.700 or later version, you need to configure the ArkUI-X project module and project ID in the **.arkui-x/arkui-x-config.json5** file in the project directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/LEATgANIRES-AXLb0F8npg/en-us_image_0000002229758465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E3D17B10A53ACBB2C239453325CEDAC93E2AAA2F1B5248330FC5ED7C50FF0A9)

Due to the change of configuration location, if you use DevEco Studio 4.0.0.700 or a later version, you need to manually migrate and adapt the historical project template to the new project structure. The migration procedure is as follows:

1. Delete the ArkUI-X project identifier (**"crossplatform": true**) from **build-profile.json5** file in the project directory.
2. Create the **arkui-x-config.json5** file in the **.arkui-x** directory of the project and configure **"crossplatform": true** in this file. You can also configure the module names of all ArkUI-X modules in **"modules"**.
  The project structure after migration is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/AHE4-Wu9RC6d2Y1VYpq2ng/en-us_image_0000002229758461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=010126F54B555DB66DFF538B390E2BE122315908F69B74043BB91D45266C1B3F)
3. After migration, choose **File** > **Sync and Refresh Project** on the menu bar to synchronize, recompile, and build the project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/cFgpzNrxQUCBYdxngiAq9g/en-us_image_0000002229603993.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=6573BB3B6242B5776FDBE45917B182315A63948DC59B6F33BD7A718BF440923B)
