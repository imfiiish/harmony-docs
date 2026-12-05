---
title: "Requesting a Debug Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugprofile-0000001914423102
fileName: agc-help-add-debugprofile-0000001914423102
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Debugging Your App (HarmonyOS)"
updated: "2026-06-01 03:30:12"
---
# Requesting a Debug Profile

A profile is in .p7b format and includes the HarmonyOS app or atomic service package name, digital certificate information, certificate permissions that can be requested by the HarmonyOS app or atomic service, and the list of devices that allow app or atomic service debugging (if the app or atomic service is of the release type, the device list is empty). Each HarmonyOS app or atomic service package must contain a profile.

Profiles are classified into debug profiles and release profiles based on application scenarios.

- Debug profile: used for debugging an app or atomic service. If only one debugging device is required and automatic signing is supported, you are advised to use automatic signing provided by DevEco Studio. In this case, you do not need to obtain a debug profile. If you use multiple debugging devices or perform debugging when the network is disconnected, then manual signing is needed. In this case, you need to request a debug profile and download it.
- Release profile: used for releasing an app or atomic service. To release an app or atomic service on AppGallery, you need to request a release profile and download it, which will be used for packaging.

After obtaining the [debug certificate](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-debugcert-0000001914263178) and debug profile, you can use DevEco Studio to [manually configure the signing information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section1240072619462), and then [start debugging](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-debug-device).

You can request up to 100 profiles for an app.

#### Before You Start

- Ensure that you have an existing app or atomic service built for HarmonyOS 3.1/4.0 or earlier, or an existing draft app or atomic service with an undetermined HarmonyOS version.
- Request a debug certificate and register a debugging device.
- Obtain the permission to access debug profiles for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/D-1WBvsaTG-dCdWygP0yHA/en-us_image_0000002489379312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=1A0B9D04296D03A6EB8C6B14560D0AEE02EAB69B438F2AE49E93A837E88B38F2)
3. On the Add profile page, configure mandatory information including the app name and profile name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/eUuBIIJERxSj7bX3aEw1Gw/en-us_image_0000002500496286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5D08317B1481CFBD18A9F0E8D1976A4BA3FE74A504AD1AE260014982A1AF36AF)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the app for which you want to request a debug profile. |
  | Package | The value is automatically displayed after an app name is selected. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **Debug**. |
  | Certificate | Click **Select** and select a debug certificate. CAUTION: You cannot select a release certificate for a debug profile. |
  | Device | Click **Select** and select one or more debugging devices. You can select up to 100 debugging devices. Deleted devices cannot be selected. |
4. (Optional) Request permissions.
  For the **App name** field, if you select an app or atomic service of HarmonyOS 3.1, 4.0, or earlier, or a draft app or atomic service whose HarmonyOS version is not specified, the **Permissions to request** field will be displayed in the lower part of the **Add profile** page. Request the restricted permissions through the **Permissions to request** field if they are needed by your app or atomic service. Otherwise, your app or atomic service cannot be installed and debugged on a debugging device.
  Select
  Restricted permissions (earlier than HarmonyOS API 9)
  and click
  Select
  . In the displayed window, select the permissions you want to request. Only the
  ohos.permission.READ_CONTACTS
  and
  ohos.permission.WRITE_CONTACTS
  permissions can be requested.
  - Restricted permissions can be used within your app or atomic service only in special scenarios and to implement specific functions. Learn more about the scenarios and functions that request such permissions. When requesting restricted permissions for your app or atomic service, ensure that information about the scenarios and functions that need such permissions is correct.
  - If the restricted permissions used in your app or atomic service exceed the scope you request, or the functions and scenarios that use the permissions are beyond the scope specified when you requested the permissions, your app debugging will be affected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ce/v3/9WRSM3vETZKhV1bgtSmB4w/en-us_image_0000002363379033.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=ECEA9D6A0C015D6E2F8BFBFAEADF355E4C47241FF33C6E3FB56E4ADBFFF5C203)
5. Click Add in the upper right corner. After the debug profile is successfully requested, the profile information will be displayed on the Profiles page. Click Download to save the generated profile to the local device for subsequent signing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/0G8bV5DPSJusTyK5r39Ctg/en-us_image_0000002070882112.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=E26A6A8FF598699C108A68C18DE3EED8FBD987DC5EED45BF7A637273D96BFFCA)
  - The debugging device bound to a debug profile in Effective state can be changed. To do so, click Edit device and select the desired debugging device.
    - After the debugging device is changed, a new debug profile will be generated. Download the new profile after the status changes to Effective.
    - If you want to add a new debugging device, follow the instructions in Registering a Debugging Device to add the device to the device list of AppGallery Connect. Then click Edit device, select the new device, and download the debug profile again.
    - For an invalid or revoked debug profile, you can only view its bound devices.
    - If the profile becomes invalid or revoked, it will be no longer available. In this case, you need to request a new profile.
  - To view more information about the profile, including the certificates, devices, restricted permissions bound to it, click View.
