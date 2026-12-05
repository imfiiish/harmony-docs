---
title: "Configuring Signing Information and Adding a Fingerprint"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints
fileName: account-sign-fingerprints
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Getting Started"
updated: "2026-12-02 11:48:37"
---
# Configuring Signing Information and Adding a Fingerprint

Refer to [Application Development Preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview) to complete the following operations:

1. Create an app in AppGallery Connect and create an app project in DevEco Studio.
2. Configure the signing information. For development and debugging, DevEco Studio 26.0.0 Beta2 introduces a more efficient automatic signing solution. You can choose either of the following methods to sign apps during the debugging phase.
  - [Automatic signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto):
    If the app runs on a HarmonyOS version earlier than HarmonyOS 6.0.0(20), only the youth mode APIs support automatic signing.
    If the app runs on HarmonyOS 6.0.0(20) or later, all APIs support automatic signing.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/lt_PZD8ORJ-OiFGvH5aFsg/en-us_image_0000002828550151.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C3968463C2EFC40505D1D76EC73E4CA2C8F5D086D6CB7381C9FD5C38826C351)
  - [Manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual):
    All APIs support manual signing.
3. Add a public key fingerprint.
  For the **release phase**, refer to the [Release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app) section to reconfigure the signing information and (mandatory) add the public key fingerprint.
  - Check whether a public key fingerprint needs to be configured. If the app integrates only youth mode–related services or if **compatibleSdkVersion** is 20 or later, configuration of the public key fingerprint is not required. In all other scenarios, it must be configured.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/kCKNVH4wSWycBCJwXsYJvQ/en-us_image_0000002828670079.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C9B74B848CBE6B915E843F008745BBB1166BC010FE537F3D8E826204466BE83)
  - Check whether the public key fingerprint is successfully configured. Go to [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject), select the corresponding project and app, and check the public key fingerprint.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/XJBo0OkdQg--i-S-oKS6bQ/en-us_image_0000002800270190.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=CB020CD1B2DD299476A3FB841111E39A542DC779B8C5244C9034374AE130D1F5)
  - The public key fingerprint will take effect within 25 hours after being added.
    **(Optional)** Ten minutes after configuring the public key fingerprint, you can change the value of **versionCode** in the project's **app.json5** file to validate the fingerprint.
    **Figure 1** Before
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/lipGvFqZS5iI4oNizQmZ_Q/en-us_image_0000002800270188.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCD732F50AFF8B6CCC81CEE56C6E0856967E3C0A5C501DFBC103433E06FBA0C5)
    **Figure 2** After
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/XDC71Tf7SfaO-pr1vo7QNQ/en-us_image_0000002800110256.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=B6DA3231C8FDD79D0E97245DBDA48D3973D73B9F818334315A6BEBED8672E18D)
