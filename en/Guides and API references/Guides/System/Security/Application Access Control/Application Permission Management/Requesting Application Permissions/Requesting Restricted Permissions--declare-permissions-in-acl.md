---
title: "Requesting Restricted Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl
fileName: declare-permissions-in-acl
lang: en
section: "Guides and API references > Guides > System > Security > Application Access Control > Application Permission Management > Requesting Application Permissions"
updated: "2026-12-02 11:53:30"
---
# Requesting Restricted Permissions

Generally, restricted permissions are unavailable to third-party applications. If your application needs restricted permissions due to service requirements, request the permission certificate from AppGallery Connect.

Before you start, check that your application meets the requirements for requesting restricted permissions. To avoid your release request from being rejected, you are advised to use the alternative solutions such as pickers and security components preferentially. Restricted permissions are granted only when the related conditions are met.

Before an application is released in AppGallery Connect, the restricted permissions requested by the application will be checked based on their intended purposes. If your application requires restricted permissions, you must provide a permission explanation for each restricted item and upload a video demonstrating the usage scenario. For details, see [Releasing a HarmonyOS App](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-app-guide-0000002287176372).

If you have not obtained the permission certificate from AppGallery Connect, the application installation will fail even if the restricted permissions are declared in the configuration file.

#### Application Procedure

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/UM-LpqmDR5OeAz-UavbbMg/en-us_image_0000002800269712.png?HW-CC-KV=V1&HW-CC-Date=20261205T130430Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F2B91037CE2F499C977974E1ADF33FE20683F676EFFD795A43C4B716D2901F0)

The numbers in the preceding figure are described as follows:

1. You can check whether the permissions to be requested are restricted by referring to [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions). Only restricted permissions need to be reviewed by AppGallery Connect.
  The application for restricted permissions will be processed within the specified review period. You can check the review period of each permission in [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions).
  The review result will be sent to you via the interaction center and email. Please wait patiently.
2. You can check the introduction, available scenarios, and recommended solutions of each restricted permission in [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions).
  You must ensure that your application meets the conditions for requesting the [restricted permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions). Otherwise, your request for releasing the application will be rejected.
3. Apply for a profile file in [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and apply for the corresponding restricted permissions.
  The requested profile will be used for subsequent application signing configuration. You need to [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) in AppGallery Connect.
  If an application needs restricted permissions, you must request the permissions when requesting a release profile on the **Add profile** page. Otherwise, the application will be rejected during review.
  - Ensure that the information about the scenarios and functionalities you provided for requesting the restricted permissions are correct.
  - If the intended use or applicable functionality of the restricted permission you request does not align with the scope of the permission itself, the application release request will be denied.
  - In the debugging phase, you can also use DevEco Studio to automatically sign the application. During the automatic signing process, DevEco Studio requests restricted permissions from AppGallery Connect, so you can use them directly
  - In the release phase, you must manually request restricted permissions by referring to Requesting a Release Profile.
4. [Declare permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) in the configuration file.
5. Determine whether user authorization is required based on the **Authorization mode** in [Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions).
6. (Optional) For the user_grant permissions, you must also [Requesting user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization) via a dialog box.
