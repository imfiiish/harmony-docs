---
title: "Requesting a Debug Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278
fileName: agc-help-debug-profile-0000002248181278
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Profiles"
updated: "2026-07-17 01:58:11"
---
# Requesting a Debug Profile

The entrance for requesting ACL permissions has been moved to the **ACL permissions** tab page on the **Project settings** page. When creating a profile, you can only add the ACL permissions that have been obtained. To use an ACL permission, [request it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138) and then create a profile.

In the debugging phase, you need to configure a debug profile to perform manual signing. You can request a debug profile and download it by referring to this document. For details about how to perform manual signing, please refer to [Signing Your App/Atomic Service Manually](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing#section297715173233).

You can request up to 100 profiles for an app.

#### Before You Start

- Create a HarmonyOS app or create an atomic service.
- Request a debug certificate and register a debugging device.
- (Optional) Request ACL permissions.
- Obtain the permission to access debug profiles for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/9we6gwdvSIqFnAMfNMhP1Q/en-us_image_0000002517519027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=9ACDE72DBA50812E9C5D978D287192250C4FABFFB7BCBA015EEFFFA1DC99E59A)
3. On the Add profile page, configure mandatory information including the app name and profile name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/G_znTm_-Rt2D1QhY5Iyy_A/en-us_image_0000002532175839.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=CECBA32B5433E2D23DD0215BE7FADF512458AC317B51C7388D31BDF0B91190F0)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the app for which you want to request a debug profile. |
  | Package | The value is automatically displayed after an app name is selected. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **Debug**. |
  | Certificate | Click **Select** and select a debug certificate. CAUTION: You cannot select a release certificate for a debug profile. |
  | Device | Click **Select** and select one or more debugging devices. You can select up to 100 devices. Deleted devices cannot be selected. |
4. (Optional) If you have requested and obtained ACL permissions for your app or atomic service, add these permissions to the profile so that you can use them. If ACL permissions are not involved, skip this step.
  After you select an app name, the **Permissions to request** field will be displayed in the lower part of the **Add profile** page. If you select **Restricted ACL permissions (HarmonyOS API 9 or later)**, all ACL permissions obtained by your app or atomic service will be added to the profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/jBDVlwOdTZCASUs8wKW3fA/en-us_image_0000002568450292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3FD60BEBF0268DCF04435D10B4915DE228748C366D71B7C9351EAC702962A00)
  Click
  View
  to view the ACL permissions that have been obtained by the app or atomic service in the displayed dialog box.
  If your app or atomic service has not obtained any ACL permissions or you want to add more ACL permissions, click the **request here** link to go to the **ACL permissions** tab page to request the permissions. For details, please refer to [Requesting ACL Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138#section156171230179). After obtaining the ACL permissions, add them to the profile by referring to this chapter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/-D-8YFl4QXulH5CkaqAyig/en-us_image_0000002568596048.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=B13414E6470312A8E00788D8BC4E4887CBB437AD6A3826ECA9F81E29BC31627B)
5. Click Add in the upper right corner. The debug profile is successfully requested.
  If the fingerprint of the debug certificate associated with the profile has not been configured for the app or atomic service, you will be prompted to do so. For details, please refer to [Configuring a Public Key Fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933). This step is required only when the app or atomic service has integrated Huawei open capabilities that depend on the public key fingerprint.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b0/v3/zhoG8P35SZm_3wgzG_1_gA/en-us_image_0000002493635617.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=CDEA8DDCD7C2979F57049FC258D6462702C5A164D15EDDD84E6392C8C4C487DB)
6. Click Download to save the generated profile to the local device for subsequent signing.
  - A profile becomes effective once it is successfully requested. If the profile becomes invalid or revoked, it will no longer be available. In this case, you need to request a new profile.
  - If you have modified the ACL permissions after creating a profile, create a new profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/CrbORBNCTrWk5-q1NmLudA/en-us_image_0000002433831684.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=70773241D834FB213D78310E8CF037C8769B5FFD9009529C535B7307752853FB)
7. (Optional) Change the debugging devices bound to a debug profile in Effective state. To do so, click Edit device and select the desired debugging devices.
  - After the debugging devices are changed, a new debug profile will be generated. Download the new profile after its status changes to Effective.
  - If you want to add a new debugging device, follow the instructions in Registering a Device to add the device to the device list in AppGallery Connect. Then click Edit device, select the new device, and download the debug profile again.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/tLkznfTCS6eOVO7MneW50w/en-us_image_0000002527393877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BCD0EC262F3420A8B7C00423BB1E7E5FEF423161405D8B0BAE402D75962287C)
