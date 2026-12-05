---
title: "Requesting a Release Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releaseprofile-0000001914714796
fileName: agc-help-add-releaseprofile-0000001914714796
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Releasing an App > Releasing an App (APP)"
updated: "2026-06-01 03:30:18"
---
# Requesting a Release Profile

A profile is in .p7b format and includes the HarmonyOS app or atomic service package name, digital certificate information, certificate permissions that can be requested by the HarmonyOS app or atomic service, and the list of devices that allow app or atomic service debugging (if the app or atomic service is of the release type, the device list is empty). Each HarmonyOS app or atomic service package must contain a profile.

Profiles are classified into debug profiles and release profiles based on application scenarios.

- Debug profile: used for debugging an app or atomic service. If only one debugging device is required and automatic signing is supported, you are advised to use automatic signing provided by DevEco Studio. In this case, you do not need to obtain a debug profile. If you use multiple debugging devices or perform debugging when the network is disconnected, then manual signing is needed. In this case, you need to request a debug profile and download it.
- Release profile: used for releasing an app or atomic service. To release an app or atomic service on AppGallery, you need to request a release profile and download it, which will be used for packaging.

After obtaining the [release certificate](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-releasecert-0000001946273961) and release profile, you can use DevEco Studio to [configure signing information for your project](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section280162182818), [build an APP package that carries the signing information required for release](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section1992513343374), and release the [HarmonyOS app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseapp-non-next-0000002179322402) or [atomic service](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-harmonyos-releaseservice-0000001946273965) in AppGallery Connect.

You can request up to 100 profiles for an app.

#### Before You Start

- Ensure that you have an existing app or atomic service built for HarmonyOS 3.1/4.0 or earlier, or an existing draft app or atomic service with an undetermined HarmonyOS version.
- Request a release certificate.
- Obtain the permission to access release profiles for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2a/v3/jbI87K-MSMKtLCeY0BfcUg/en-us_image_0000002489379312.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=860639407E8F9EE4EB79C80956FDB80BD54B238F457272EB3F280100B35A7D16)
3. On the Add profile page, configure mandatory information including the app name and profile name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/PjUYHHfTTrmeBqEycxbsFg/en-us_image_0000002532556601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B46AA45BC71F48C4F10860B5B5FE7E5298E9A11B306557DA6C6FF17A0D9AE35)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the app for which you want to request a release profile. If no app has been created, go to **App IDs** and [create an app](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-createharmonyapp-0000001945392297). |
  | Package | The value is automatically displayed after an app name is selected. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **Release**. |
  | Certificate | Click **Select** and select a release certificate. |
4. (Optional) Request permissions.
  For the **App name** field, if you select an app or atomic service of HarmonyOS 3.1, 4.0, or earlier, or a draft app or atomic service whose HarmonyOS version is not specified, the **Permissions to request** field will be displayed in the lower part of the **Add profile** page. Request the restricted permissions if they are needed by your app or atomic service in some special scenarios. Otherwise, your app or atomic service will be rejected during review.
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
  - If the restricted permissions used in your app or atomic service exceed the scope you request, or the functions and scenarios that use the permissions are beyond the scope specified when you requested the permissions, your app release will be affected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/lDXl1-SgRQO-B9spmkD-MQ/en-us_image_0000002329344688.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=18563A94F569E5C582006FAAEAFBC78A452D845910B9E975E258F527DB47F7D0)
5. Click Add in the upper right corner. After the release profile is successfully requested, the profile name and type, and other information will be displayed on the Profiles page. Click Download to save the generated profile to the local device for subsequent signing and release.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/yPrrkAd4Q5igBZc2aT_xVg/en-us_image_0000002106683533.png?HW-CC-KV=V1&HW-CC-Date=20261205T130701Z&HW-CC-Expire=31536000000&HW-CC-Sign=2FD620B03AF70F30BBBFB7BF3BC64C7FD28F31E239A45E83FB9EF86AD4DD3505)
  If the profile becomes invalid or revoked, it will be no longer available. In this case, you need to request a new profile.
