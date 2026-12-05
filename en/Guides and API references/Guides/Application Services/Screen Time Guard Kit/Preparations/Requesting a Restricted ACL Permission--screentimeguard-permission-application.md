---
title: "Requesting a Restricted ACL Permission"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-permission-application
fileName: screentimeguard-permission-application
lang: en
section: "Guides and API references > Guides > Application Services > Screen Time Guard Kit > Preparations"
updated: "2026-12-02 11:48:47"
---
# Requesting a Restricted ACL Permission

Before calling capabilities of Screen Time Guard Kit, ensure that you have obtained the ACL permission **ohos.permission.MANAGE_SCREEN_TIME_GUARD**. This permission allows an app to call the screen time guard APIs to perform operations such as restricting screen usage, controlling app access, and managing screen usage time. The application and configuration process is as follows:

Currently, the permission request entry is available only to enterprise developers.

1. Before [requesting a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) and [a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090), you need to [request the corresponding ACL permission](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138).
2. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/), click **Development and services**, find your project, and click the app for which you want to request the ACL permission. On the **Project settings** page, click the **ACL permissions** tab, and request ACL permissions for your app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/TWK8e4AbTr-7sZp0S1oFbQ/en-us_image_0000002828670461.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=63340937DCD2BA36F5744A0C16BB936F14FB4153A86B2358DD06B8A1FE225793)
3. Read the precautions carefully and then select **I have read the above notes** in the **Permissions not obtained** section. Enter **ohos.permission.MANAGE_SCREEN_TIME_GUARD** in the search box, select this permission from the search result, and request it.
4. Fill in the use case based on your actual business requirements and submit it. The approval process takes 3 business days.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/EcvsfuZ4QuezkSxI8LqWVg/en-us_image_0000002800270572.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D4BDAFD0EC52DA3B7855A58691C59B8AD519B68E2CC816236064928532694B7)
5. When requesting a profile after your permission request is approved, select **Restricted ACL permissions (HarmonyOS API 9 or later)** for **Permissions to request**, and click **Select**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/HmODrnjnQ-yWhmDtz9BYRw/en-us_image_0000002800110638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=6A4A464FBF187F7CB261D9BF5D29901F0DB0C7E5A48E6EC666D3812D6CDBC06C)
6. In the displayed **Select restricted ACL permission** window, select the obtained permission, and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/76/v3/ZjeWVFUHQ2S_sdz-LN630Q/en-us_image_0000002828550531.png?HW-CC-KV=V1&HW-CC-Date=20261205T130505Z&HW-CC-Expire=31536000000&HW-CC-Sign=4F2AEE025F432821D9C794109C91015BACA7EB03523659878B6204153361A35C)
7. Click **Add** to generate a new profile. Download the profile and use it to replace the old one by referring to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-manual).
8. Add the **ohos.permission.MANAGE_SCREEN_TIME_GUARD** permission to the **module.json5** file of the **entry** module in your project.
  ```
  "requestPermissions": [{
    "name": "ohos.permission.MANAGE_SCREEN_TIME_GUARD"
  }]
  ```
