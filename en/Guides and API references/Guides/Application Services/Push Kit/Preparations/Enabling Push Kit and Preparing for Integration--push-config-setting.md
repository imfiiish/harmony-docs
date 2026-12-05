---
title: "Enabling Push Kit and Preparing for Integration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-config-setting
fileName: push-config-setting
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Preparations"
updated: "2026-12-02 11:48:46"
---
# Enabling Push Kit and Preparing for Integration

Before enabling Push Kit and integrating it into your app, create a project and an app by referring to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview).

Since HarmonyOS NEXT Developer Beta2, you no longer need to configure the public key fingerprint and client ID when integrating Push Kit.

#### Procedure of Enabling Push Kit

Before developing, debugging, or releasing an app that uses Push Kit, you need to enable Push Kit for your project in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html).

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/p-UpETvOR3KaDUBiHptvuQ/en-us_image_0000002800270516.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=448B5674D9BBA992D7FC1316F2E6BAA419674A22062C41C86FA1403593119F60)
2. Find and click the desired project in the project list, and click the app for which you need to set Push Kit parameters.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/73/v3/wnPTZ0GBQB6N7EbrjnUkkQ/en-us_image_0000002800110580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2540BD391D8C4B84DCCECD3E5888A795F94D6AB15D74185AE8EC3859041072A)
3. Go to **Grow** > **Push Kit** and click **Enable now**. In the dialog box that is displayed, click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/rPwZXe5PRpGUuig_Dgrq5A/en-us_image_0000002828550475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=68C621AAED702E96681064AE094AE913DF4D0E94A05A31936DD6A46AA43598A4)
  Push Kit is enabled at the project level. If it has been enabled for any app in the project, you do not need to enable it again when adding a new app.
4. If no data processing location is configured for the project, click **OK** in the dialog box displayed. Then a dialog box for setting the data processing location will be displayed. Set the data processing location in the dialog box, and click **OK**.
  If you need to reset or update the data processing location later, please refer to [Setting the Data Processing Location](#optional-setting-the-data-processing-location).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d6/v3/GndUE9h1SlKcSEHhWzlJzw/en-us_image_0000002828670407.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B3266BD83B107A7E0FC24D20BA1173DA4B495442AEEB54512289F14CCB3DE8C)
  - For details about the countries/regions where Push Kit is supported on wearables, please refer to Supported Countries/Regions. You can set the data processing location based on the service scope of your app.
  - For other devices, Push Kit is available only in the Chinese mainland, and the data processing location is fixed to China.

After the preceding steps are complete, Push Kit is enabled for your project. You can go to **Project settings** > **Manage open capabilities** to view Push Kit details, and go to **Grow** > **Push Kit** to set notifications, view reports, or modify configurations.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/mAQjLr0TQLK63yd0_c6SvQ/en-us_image_0000002800270518.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=19BC713C7D5052D9C5809C1EDD5BCFB3C89EE2A34C4ABBB46D98B3677B8C0FD3)

#### Development and Debugging

Before app development and debugging, you need to generate a keystore file and a certificate request file, apply for a debug certificate and profile, register a device, and configure the signature. Since DevEco Studio 6.0.0 Beta5, you can use the more efficient [automatic signing](#automatic-signing-recommended) solution to complete the preceding configurations. In earlier versions, you have to use the [manual signing](#manual-signing) method.

#### Automatic Signing (Recommended)

[Automatic signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section18815157237) is used only in the development and debugging phase. It provides a quick debugging and testing solution for you and is applicable to most scenarios. For complex debugging scenarios or app release, [manual signing](#manual-signing) is required.

1. Open your project in DevEco Studio, click the project structure icon in the upper right corner, and sign in to your [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) account that has been registered for the project to be developed on the **Signing Configs** tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/hJPU9w0wRc-kalfVTR0NsQ/en-us_image_0000002800110582.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=D6CFEC7E22EC258DCE1ADBF89EC95BF046E67337029AD7BA79194C3EC8C1C8AB)
  The following information is displayed when the sign-in is successful.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/er7GxQfRSEittAxoof6IPA/en-us_image_0000002828550477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2CABB2D44084112DB65E91A312949024D3F6159C8D82C1AA806C1A0DF9E397E)
2. Select **Automatically generate signature** and **Associate with registered application** (ensure that the bundle name is the same as the app bundle name in the project).
3. Scroll to the bottom of the page and click **Enable open capabilities**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/WgrxGoEiQ8mpissMUZ7z7g/en-us_image_0000002828670409.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8F9A9732DB351015C7EEDF8173C7CDC7A53AF55180E284DC5126624B15A254B)
  On the **Permission Management** page, select **Push Kit** and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/0MFOA1IIS66NjdEtZLTBJA/en-us_image_0000002800270520.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=CABDDF26633A87610983D4A7F7E5813E66DAB3786BBA75EA18113DF47EFA6220)

Now, you can start debugging the client code in DevEco Studio.

#### Manual Signing

You should [sign your app manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section297715173233) in scenarios where [automatic signing is restricted](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section54361623194519) or [app release](#app-release) is involved.

1. Apply for a debug certificate in AppGallery Connect.
2. Register a test device in AppGallery Connect.
3. Ensure that you have enabled Push Kit by following instructions in Procedure of Enabling Push Kit.
4. Apply for a debug profile in AppGallery Connect.
5. Configure the signing information in DevEco Studio.

For details, please refer to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section297715173233).

#### App Release

Before releasing an app, you need to configure the release signature. Ensure that you have enabled Push Kit by following instructions in [Procedure of Enabling Push Kit](#procedure-of-enabling-push-kit). Then, [apply for a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) again, and [sign your app manually](#manual-signing). For details, please refer to [Configuring Signature Information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section945904791115).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/2O7JGO3kQXmtRVcEYmh8ww/en-us_image_0000002800270518.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=68DFD829E407C5461B1C4CB6EA1BAF4286E7DFED70C0C645F78416C910BC4756)

#### Applying for Scenario-Specific Message Permissions

Push Kit supports a wide range of scenario-specific message types. Some of the types require specific permissions to reach users, including the notification message self-classification permission, the text-to-speech message permission, the MDM message permission, and the in-app call message permission. For details about how to apply for each permission, please refer to [Applying for Scenario-Specific Message Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right).

If you have not applied for the notification message self-classification permission, **Push Kit will classify notification messages as news and marketing messages by default**. The maximum number of news and marketing messages that can be pushed by your app to each device on a daily basis is either **2** or **5**, depending on your app category. If your upper limit is reached, send test messages or apply for the self-classification permission.

#### (Optional) Configuring the Message Receipt Function

You can leverage the [message receipt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt) function to learn about the status of a message after it is delivered to the device and locate faults. Go to **Grow** > **Push Kit** > **Settings**, and enable or disable the [message receipt](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-msg-receipt) function at the project and app levels.

- If the message receipt function has been enabled at the project level but not for a specific app, this app will use the project-level message receipt.
- If the message receipt function has been enabled at the project level and also for a specific app, this app will use the message receipt enabled for itself.

#### (Optional) Setting the Data Processing Location

The data processing location is set for the first time when you [enable Push Kit](#procedure-of-enabling-push-kit). You can reset or update the data processing location later on the **Data processing location** tab page under **Project settings**.

If the data processing location is different from the server location or the location of users that the app serves, push messages may fail to be delivered.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, click the desired project, and go to **Project settings**.
2. Click the project for which you want to set the data processing location.
3. Go to **Project settings** > **Data processing location**, and click **Edit**.
4. Set a data processing location as required.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/GK4wNXHjStyFEhMvNRgFog/en-us_image_0000002800110584.png?HW-CC-KV=V1&HW-CC-Date=20261205T130504Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E6C0F099F77F070D578B171A3102A8F5FDBFC4F7FE3D87DBD236FB2BA227F39)
5. Click **Save**.
