---
title: "What should I do if the debug signature configuration is abnormal?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-signature-service-18
fileName: faqs-signature-service-18
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Signing Service"
updated: "2026-05-15 01:46:30"
---
# What should I do if the debug signature configuration is abnormal?

#### The error message "Bundle name *** does not exist." is displayed.

**Possible Causes**

The uploaded application or atomic service does not exist in AppGallery Connect. As a result, the verification fails.

**Solution**

Method 1:

1. In the error message dialog box, click **Add App ID**. In the displayed DevEco Studio window, add basic information of the application or atomic service, and click **OK**.
  - Project: project name. You can input a new project name or select an existing project from the drop-down list.
  - App type: application type, which is HarmonyOS application or atomic service.
  - App name: application name displayed on the details page in Huawei AppGallery.
  - App package name: application bundle name. This field is mandatory only when App type is the HarmonyOS application. The field value must be the same as the bundle name of the project and cannot be changed.
  - App category: application category.
  For details about the requirements on the application or atomic service name and bundle name, see [Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506#section1772711713288), [Creating an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706).
2. After the application or atomic service is added, sign it.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/ClTpr8SNSou2Qm4qbLxf9Q/en-us_image_0000002428044174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F2984465929DF11FBE3DE31835B90F4E1D891AEB9B6E57532D83212F2582F35)

Method 2:

1. Go to AppGallery Connect and create an application or atomic service. The bundle name must be the same as that of the application created in DevEco Studio. For details about the creation process, see [Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506#section1772711713288), [Creating an Atomic Service](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-atomic-service-0000002247795706).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/eVlhSPuzTmKyvVV9xBdjZA/en-us_image_0000002461722685.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=7D22F5F601564FCBD1CA70A4B9641C50E4E160D41F7AB0121A7501193E591944)
2. After the creation is complete, return to the DevEco Studio page and sign it again.

#### The error message "Bundle name *** is already in use. Choose a different name, or use the team account that owns it." is displayed.

**Possible Causes**

Scenario 1: The application name and its bundle name must be unique in the Huawei AppGallery. But the bundle name of the application to create is used by another application.

Scenario 2: The application name is used by another team.

**Solution**

Method 1: Change the bundle name. Follow the instructions to add the application and sign it.

Method 2:

1. Join the target team. For details, see [Adding a Member Account](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-manageaccount-0000002306610129#section151241455193313).
2. After joining the team, change **Team** to the target team.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/8d_Og_-fQiu6abTdp5HEIg/en-us_image_0000002428203990.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=08EF7B3005DBDFF8378031D7CA3E57BA0870D99AAA271E48D17C3658EB3858E3)

#### The error message "Failed to find the capabilities.Check the following configurations: Networkconnection,HTTP Proxy,etc." is displayed.

**Possible Causes and Solution**

Scenario 1: The network connectivity is abnormal. Check and configure the network before signing. For details about how to configure the network, see [Setting Up the Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-environment-config#section10369436568).

Scenario 2: The application does not have the open capability management and ACL settings. You need to create the application again and then sign it. To check the settings and create an application, perform the following operations.

1. Go to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/) and click **Development and services**, and select the project to which the application belongs.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/Ln20vfbeTXWQfcYgTLvehw/en-us_image_0000002440458356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2F7F84F2F6A1B80DCEC80BF9F22FA8D43971F2D7B28C7352279AF7216354647)
2. Select the application and check the open capability management and ACL settings. If these settings do not exist, re-create a HarmonyOS application and add an app ID. For details, see **Creating an App ID for a HarmonyOS App**.

**Reference**

[Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506#section1772711713288)

#### The message "Failed to verify the bundle name. Check your network connection or try again after configuring a proxy." is displayed.

**Possible Causes and Solution**

Scenario 1: The network connectivity is abnormal. Check and configure the network before signing. For details about how to configure the network, see [Setting Up the Proxy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-environment-config#section10369436568).

Scenario 2: Log out of DevEco Studio, log in again, and then sign it.
