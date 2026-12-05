---
title: "Requesting an In-House Release Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-inhouse-profile-0000002283340021
fileName: agc-help-inhouse-profile-0000002283340021
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Profiles"
updated: "2026-07-17 01:58:12"
---
# Requesting an In-House Release Profile

The entrance for requesting ACL permissions has been moved to the **ACL permissions** tab page on the **Project settings** page. When creating a profile, you can only add the ACL permissions that have been obtained. To use an ACL permission, [request it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138) and then create a profile.

To release an in-house app, you need to perform manual signing using an in-house release certificate and an in-house release profile before compiling and building the package for release. You can request an in-house release profile and download it by referring to this document.

The total number of debug profiles and in-house release profiles for an app cannot exceed 100.

#### Before You Start

- Request an in-house release certificate.
- Create a HarmonyOS app and request the in-house distribution permission for the app.
- (Optional) Request ACL permissions.
- Obtain the permission to access release profiles for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/isbk4WRBSZOFPoAOGMIuNg/en-us_image_0000002517519027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F051D05E33EA4D22E51C8E203ED36428DF19DB3374BE20669CA7805129129335)
3. On the Add profile page, configure mandatory information including the app name and profile name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a0/v3/c7mT-00VQr-5apkU2bcy3g/en-us_image_0000002532337891.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F78308D58863E5918ECC399D6F45A842EBB6E08636EC18CEE96468B106F0162A)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the app for which you want to request a profile. If the message "In-house release is not supported for this app. Request" is displayed, the app does not have the in-house distribution permission. In this case, [request and obtain the permission](https://developer.huawei.com/consumer/en/verified/enterpriseDistribute) first. |
  | Package | The value is automatically displayed after an app name is selected. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **In-house release**. |
  | Certificate | Click **Select** and select an in-house release certificate. |
4. (Optional) If you have requested and obtained ACL permissions for your app or atomic service, add these permissions to the profile so that you can use them. If ACL permissions are not involved, skip this step.
  After you select an app name, the **Permissions to request** field will be displayed in the lower part of the **Add profile** page. If you select **Restricted ACL permissions (HarmonyOS API 9 or later)**, all ACL permissions obtained by your app or atomic service will be added to the profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/sJz-ZAwART-LpRq4-YKdUw/en-us_image_0000002599050969.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=6426171AB8E03D96CFF98B55FA33F2D3740517604C08C18EAA3DFA3C074ECE9D)
  Click
  View
  to view the ACL permissions that have been obtained by the app or atomic service in the displayed dialog box.
  If your app or atomic service has not obtained any ACL permissions or you want to add more ACL permissions, click the **request here** link to go to the **ACL permissions** tab page to request the permissions. For details, please refer to [Requesting ACL Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138#section156171230179). After obtaining the ACL permissions, add them to the profile by referring to this chapter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/hr-hi1DZRNe-beiysBw3HQ/en-us_image_0000002568441002.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=50337D6C2BBADF558AC4B1217418C6BC63FB508062DAEA835B0BE39F843270AC)
5. Click Add in the upper right corner. After the in-house release profile is successfully requested, the profile name and type, and other information will be displayed on the Profiles page. Click Download to save the generated profile to the local device for subsequent signing and release.
  A profile becomes effective once it is successfully requested. If the profile becomes invalid or revoked, it will no longer be available. In this case, you need to request a new profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f6/v3/s-zHdM0AQmqH6SJlPjiH8A/en-us_image_0000002467616721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=9083E5F6D1C11C5403B0ACEA7FCD8E3061A9A2DC24F8978CBEDC1614A5F8D224)
