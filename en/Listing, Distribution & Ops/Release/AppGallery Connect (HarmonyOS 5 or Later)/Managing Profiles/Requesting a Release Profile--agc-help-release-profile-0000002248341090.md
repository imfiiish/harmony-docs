---
title: "Requesting a Release Profile"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090
fileName: agc-help-release-profile-0000002248341090
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Profiles"
updated: "2026-07-17 01:58:12"
---
# Requesting a Release Profile

The entrance for requesting ACL permissions has been moved to the **ACL permissions** tab page on the **Project settings** page. When creating a profile, you can only add the ACL permissions that have been obtained. To use an ACL permission, [request it](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138) and then create a profile.

In the release phase, you need to perform manual signing again using a release certificate and a release profile before compiling and building the package for release. You can request a release profile and download it by referring to this document. For details about how to perform manual signing, please refer to [Configuring Signature Information](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-publish-app#section280162182818).

You can request up to 100 profiles for an app.

#### Before You Start

- Create a HarmonyOS app or create an atomic service.
- Request a release certificate.
- (Optional) Request ACL permissions.
- Obtain the permission to access release profiles for your account role.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Profiles. On the page displayed, click Add in the upper right corner.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/5C0R9F0bQXmLbjDv_FJ7EA/en-us_image_0000002517519027.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6A3625E9BC1C3460749D726CCAED8129F201C577ABDC43860BF335D9AB0D813)
3. On the Add profile page, configure mandatory information including the app name and profile name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/8ZHzltzPQoOsoZa2aDMjBw/en-us_image_0000002500377174.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=B031D08C24AC0D818D89BA3C8C9D05A5BCA544D0D934CE171A5F3887BCE19504)
  | Parameter | Description |
  | --- | --- |
  | App name | Select the app or atomic service for which you want to request a release profile. |
  | Package | The value is automatically displayed after an app name is selected. |
  | Profile name | Enter no more than 100 characters. |
  | Type | Select **Release**. |
  | Certificate | Click **Select** and select a release certificate. |
4. (Optional) If you have requested and obtained ACL permissions for your app or atomic service, add these permissions to the profile so that you can use them. If ACL permissions are not involved, skip this step.
  After you select an app name, the **Permissions to request** field will be displayed in the lower part of the **Add profile** page. If you select **Restricted ACL permissions (HarmonyOS API 9 or later)**, all ACL permissions obtained by your app or atomic service will be added to the profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/1gXPhb_SSuyS_dSGRJdwmQ/en-us_image_0000002568610702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=168BD278C3A8B8F2FF3F748D4F4B1823DFC1D2EEB776A79B9709CC03B35553A4)
  Click
  View
  to view the ACL permissions that have been obtained by the app or atomic service in the displayed dialog box.
  If your app or atomic service has not obtained any ACL permissions or you want to add more ACL permissions, click the **request here** link to go to the **ACL permissions** tab page to request the permissions. For details, please refer to [Requesting ACL Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-apply-acl-0000002394212138#section156171230179). After obtaining the ACL permissions, add them to the profile by referring to this chapter.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/RTMiMrpXQuaUWwEVX2UC2g/en-us_image_0000002599080249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=25096121C35E3A3D4420E33F0110ED27754221E4C7281B4A71041BCD75979191)
5. Click Add in the upper right corner. Then the release profile will be successfully requested, and the fingerprint of the release certificate associated with the profile will be automatically added to the app or atomic service.
  If the Huawei open capabilities integrated into the app or atomic service depend on the public key fingerprint, you **do not need to** manually configure a public key fingerprint. If no fingerprint configuration is required, ignore the message.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/pPXc2SbbRZi2FUsCR9Kyew/en-us_image_0000002493639877.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=75E9F5D28378A4D7D7A4C257B7C537A3955D13E698C25EA8C5A0FFECEE6A3B85)
  If the number of certificate fingerprints added to the app or atomic service reaches the upper limit, [delete some unnecessary public key fingerprints](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section459617810019) before [manually configuring a public key fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-fingerprint-0000002278002933#section7398154810570).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/QN_dIjaQQ46TQWtYfBi5lg/en-us_image_0000002493648157.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=C5C582F1693B9D803E23A624EA0A04A3DBF76A1A450D98FB62618F5718A7AFE1)
6. Click Download to save the generated profile to the local device for subsequent signing and release.
  A profile becomes effective once it is successfully requested. If the profile becomes invalid or revoked, it will no longer be available. In this case, you need to request a new profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/BTPS6pccT92aV9y9KVsFYA/en-us_image_0000002433968054.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=F8102F80FC3F5F6CB44DD5BC4F59415631D083F9E1C91622FA0DA909AF697E6F)
