---
title: "Preparations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-config-agc
fileName: map-config-agc
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit"
updated: "2026-12-02 11:48:15"
---
# Preparations

[Enable Map Kit](#enabling-map-kit) first, [make necessary preparations](https://developer.huawei.com/consumer/en/doc/harmonyos-guides/application-dev-overview), and then proceed with the subsequent development activities.

- Starting from HarmonyOS 5.0.2(14), you do not need to configure the public key fingerprint and client ID.
- You can enable Map Kit via DevEco Studio 6.0.0 Beta5 or later versions.

#### Enabling Map Kit

Map Kit can be enabled:

- Via DevEco Studio
- In AppGallery Connect

Method 1: Enabling Map Kit via DevEco Studio

1. Sign in to DevEco Studio.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/ZG4IWPWsTYCID0rNkZTOEA/en-us_image_0000002828670293.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=2123E7D62089A1EBA0D618A44FB534FD0D8AF3B1720931034A8CC50A89652043)
2. Go to **File** > **Project Structure**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/4g7k9TrXQ3Ko06aYxam-Mg/en-us_image_0000002800270404.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=A31833B8A19AC36150F84D0923C7CA4A5955882E717C46A518DBCFCAD5E31A2A)
3. On the **Signing Configs** page, click **Enable open capabilities**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/sU-a6b_dTryOp9vMtQngmg/en-us_image_0000002800110470.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD9BCB75BC7970E8B09DED6E3E1094D5856A32570779464E7C56DEC9D016F5B6)
4. Select **Map Kit** and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fb/v3/QGFnOONVQgqC2tqhPYFciw/en-us_image_0000002828550365.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C2A486818643392A353CBB920EF77719E42C7F943AAFA63172E881457908D93)
5. Click **Apply** to apply the Map Kit configuration and click **OK**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/7ypuW28iQIuxXDgtkwsf-w/en-us_image_0000002828670295.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B07BF7B0506D95B922A4CB642B386F7B9D119D16384EAF47B48A276626A1731)

Method 2: Enabling Map Kit in AppGallery Connect

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/o8R6zaIiRs2piwxkvlCL0g/en-us_image_0000002800270406.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FBFDAE22CC11B4F59BF843B24EDAAFCFE692EE5648FBDFF596D3853D3783B13)
2. Find your project and click the app for which you want to enable Map Kit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/sZgVf2h5Sd6R9zo7N5QZjg/en-us_image_0000002800110472.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=328B111EEB8ADD9D82928176D40330DB8CE8DF11F1C097C88285AA200C8FC1EF)
3. Go to the **Manage open capabilities** page, select **Map Kit** and click **Save**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/XYQEuovkTyqMxEznUN31Ug/en-us_image_0000002828550367.png?HW-CC-KV=V1&HW-CC-Date=20261205T130501Z&HW-CC-Expire=31536000000&HW-CC-Sign=27335DE18068377B247BDACF3E7D3DE58331D9C003AB704389A4965DB1A54918)
4. Complete signing after Map Kit is enabled.
  - During app debugging, you must request a debug certificate, register a device, request a new debug profile after Map Kit is enabled, and sign your app manually.
  - Before releasing your app, ensure that Map Kit has been enabled. For details, please refer to Release.
    If you want to use the original profile, ensure that Map Kit has been enabled before you request this profile.
