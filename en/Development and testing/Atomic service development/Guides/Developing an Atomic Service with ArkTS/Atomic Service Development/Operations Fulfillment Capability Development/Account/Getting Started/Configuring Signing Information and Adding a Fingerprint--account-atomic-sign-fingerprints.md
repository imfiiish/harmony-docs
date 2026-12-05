---
title: "Configuring Signing Information and Adding a Fingerprint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints
fileName: account-atomic-sign-fingerprints
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Getting Started"
updated: "2026-11-19 02:50:27"
---
# Configuring Signing Information and Adding a Fingerprint

Perform the following steps by referring to **[Atomic Service Development Preparations](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-dev-preparation)**:

1. Create an atomic service in AppGallery Connect and create an atomic service project in DevEco Studio. (Skip this step if you have already created the service and project.)
2. Configure the signing information. Sign your app in either of the following ways during debugging. Note that, in development and debugging scenarios, DevEco Studio 26.0.0 Beta2 and later versions provide a more efficient automatic signing solution for you to choose.
  - [Automatic signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto):
    If the version of the HarmonyOS system running the atomic service is earlier than HarmonyOS 6.0.0(20), only the youth mode API supports automatic signing.
    If the version of the HarmonyOS running the atomic service is HarmonyOS 6.0.0(20) or later, all APIs support automatic signing.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/68/v3/21IGtwAzTTWjFMDrZ6QodQ/en-us_image_0000002787187402.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=961C355D77D04B4ED9D527C9B723A27F2B74B53B0B04D640FBDAECEB97632B3A)
  - [Manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual):
    All APIs support manual signing.
3. Add a public key fingerprint.
  For the **release phase**, refer to the [Release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app) section to reconfigure the signing information and add the public key fingerprint for atomic service release (mandatory).
  - Check whether a public key fingerprint needs to be configured. If the atomic service integrates only youth mode–related services or if **compatibleSdkVersion** is 20 or later, configuration of the public key fingerprint is not required. In all other scenarios, it must be configured.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/9Sh-7YxdRkG164DNx5MohA/en-us_image_0000002787027456.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=EDB91914194D88BD1D6AB27F064EF61592A5CF10DE82D238C451C0D5015DE208)
  - Check whether the public key fingerprint is successfully configured. Go to [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject), select the corresponding project and atomic service, and check the public key fingerprint.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/JhmQ92qsT36Hv05jaurKTA/en-us_image_0000002816266851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=A71E14A7AC8F190B8BF257EFA47DB34F14967B0A0B129973EA94907251C15101)
  - The public key fingerprint will take effect within 25 hours after being added.
    **(Optional)** Wait 10 minutes after configuring the public key fingerprint, and then update **versionCode** in **app.json5** under your project to make the public key fingerprint take effect.
    **Figure 1** Before modification
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/IU0CPAxcSt-y6HLZO0sS0w/en-us_image_0000002816266849.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE1E6BB6B5A2FC1E40F9DBF2208B1BEF8FE3A619AAB8602F9963AE4FB0F1F84D)
    **Figure 2** After modification
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/0NagZWtfSKWR8MVAmrh8gw/en-us_image_0000002816146927.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7071CD994424CD24E90DDCDC09C7F2C4F2EC80911EB6E5802E9C91A67647356)
