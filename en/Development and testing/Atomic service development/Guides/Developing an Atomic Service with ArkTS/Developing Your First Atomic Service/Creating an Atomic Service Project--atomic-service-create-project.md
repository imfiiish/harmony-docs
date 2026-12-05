---
title: "Creating an Atomic Service Project"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-create-project
fileName: atomic-service-create-project
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Developing Your First Atomic Service"
updated: "2026-11-19 02:50:09"
---
# Creating an Atomic Service Project

1. If you open **DevEco Studio** for the first time, click **Create Project** to create a project. If a project is already open, choose **File** > **New** > **Create Project** from the menu bar. Choose **Atomic Service**, select a template, and click **Next**.
  Template types supported are described as follows:
  - Empty Ability: Displays basic Hello World features. This template applies to phones, tablets, and cars.
  - Embeddable Ability: Implements an atomic service that can run on other applications in embedded mode.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c6/v3/dIM7-1VRRyyQlQT8Q1Iutw/en-us_image_0000002714524548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=9CE0E35BE7FDB456F6117B29173F2AE29F3C1A8AB97DB3251428436F335262C1)
  An atomic service does not support the native development mode. Therefore, no native project templates are available for atomic service development.
2. Click Sign In and sign in with your HUAWEI ID. You can also use the guest mode without signing in.
  The guest mode is used only to experience the atomic service development functionalities. To run and install an atomic service project developed in guest mode or a historical atomic service project on a real device, add the bundle name that has been registered with AppGallery using the developer account to the **AppScope** > **app.json5** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/Kn13pIF-S_mGt4bld1cYVA/en-us_image_0000002744123459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=E3E9EE8B1E90C6CE529B5B7C26C02EBFE244A3680B351D59E4455625D8E94AF9)
3. On the displayed page, click ALLOW.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/xkJpHIUaTzOmrGcjRXhWxA/en-us_image_0000002714524556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=401CB6B98E81B9704B9A431C5F05E018AE23D5615DAE0C8927B2CD39302C11C2)
4. Select the app ID for the atomic service. If you have not registered an atomic service application in AppGallery, click Register App ID to register a new app ID.
  Only the app IDs of atomic services are displayed on the current page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/4uOtBpw0TfCNP67PKdsyrw/en-us_image_0000002743963493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=59C2B7B59BBAB7DFA67205E3EB6A1867218D1B201A11E61C6A1454E34580D006)
5. Click Register App ID. In the displayed dialog box, input the basic information about the atomic service and click OK.
  - Project: project name. You can input a new project name or select an existing project from the drop-down list.
  - App type: The application type is AtomicService, which cannot be modified.
  - App name: name of an atomic service displayed on the details page on AppGallery. For details about the requirements on the atomic service name, see Creating an App ID for an Atomic Service.
  - App category: application category.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/rUAdtvpoTMuZZusNqyq1vA/en-us_image_0000002714364588.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=398EBC20F2CF4254BBE3301F528DAD5676492FB40F02184E7A3DEE49B767EAEA)
6. After the registration is complete, return to the DevEco Studio page. The newly generated app ID is automatically selected. Click Next.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/utLofklkTJuxwk2ar00_Uw/en-us_image_0000002743963489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFACE35429788D2A065ED446574A377E194AAD7EFB5497472FDD7C0B80C725A4)
  The bundle name of an atomic service is in the format of **com.atomicservice.[*appid*]**. The bundle name is automatically generated and cannot be manually modified. Bundle names that do not comply with the naming rules will not be displayed in the App ID drop-down list box.
7. On the project configuration page, set **Project name** and retain the default values for other parameters. Since 6.0.0 Beta5, DevEco Studio supports **Car** for **Device type**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/DJRU_acTR32g_VeNybN1Vw/en-us_image_0000002744123465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=C4812336D05989C9E177217A2D17ABFCE74C86D0BDCA53D0293A3938DDC3B7C3)
8. Click **Finish**. DevEco Studio will automatically generate the sample code and resources that match your project type. Wait until the project is created.
  The directory structure of an atomic service project is as follows.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dd/v3/zRMfhSuoTuKJnZGvtyop1w/en-us_image_0000002744123461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=3CEA625323F5EC7FEC79687945BCA1880879826E11C5529012FB100724582BB5)

- AppScope > app.json5: global configuration information of the atomic service.
- entry: HarmonyOS project module, which can be built into a HAP.
  - src > main > ets: a collection of ArkTS source code.
  - src > main > ets > entryability: entry of the atomic service.
  - src > main > ets > pages: a collection of pages contained in the atomic service.
  - src > main > resources: a collection of resource files used by the atomic service, such as graphics, multimedia, character strings, and layout files. For details about resource files, see Resource Categories and Access.
  - src > main > module.json5: module configuration file. This file describes the configuration information of the HAP file, and the device-specific configuration information and global configuration information of the atomic service. For details about the configuration file, see module.json5 Configuration File.
  - build-profile.json5: current module information and build configuration options, including buildOption and targets.
  - hvigorfile.ts: module-level build script. You can customize related tasks and code implementation.
- oh_modules: third-party library dependency information.
- build-profile.json5: configuration options of the atomic service, including signingConfigs and products.
- hvigorfile.ts: build script of the atomic service.
