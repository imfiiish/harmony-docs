---
title: "What Should I Do If the Anonymous Mobile Number Cannot Be Obtained in the One-Tap Sign-In Scenario?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-3
fileName: account-faq-3
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:48:49"
---
# What Should I Do If the Anonymous Mobile Number Cannot Be Obtained in the One-Tap Sign-In Scenario?

Perform the following steps if the anonymous mobile number cannot be obtained in the one-tap sign-in scenario:

1. If [code obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation-guide) is enabled, to prevent the **quickLoginAnonymousPhone** property from being obfuscated in the release package, add the following information to the **obfuscation-rules.txt** file of the module that contains the API for obtaining an anonymous mobile number:
  ```
  # If property obfuscation is enabled, you need to add the quickLoginAnonymousPhone property to the trustlist to prevent it from being obfuscated.
  -enable-property-obfuscation
  -keep-property-name
  quickLoginAnonymousPhone
  ```
2. Wearables do not support the function of obtaining a mobile number. In this case, error [1001500003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001500003-unsupported-scopes-or-permissions) will be returned.
3. Check whether a mobile number is bound to the HUAWEI ID. If not, show the sign-in screen that contains other sign-in options.
4. The HUAWEI ID used for one-tap sign-in must be from the Chinese mainland. Otherwise, error [1001500003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-account-kit#section1001500003-unsupported-scopes-or-permissions) will be returned.
5. Check whether you have requested the one-tap HUAWEI ID sign-in scope on the [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject) page of AppGallery Connect. If you have not requested the scope, as shown in the figure below, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-2) will be returned.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/A4h0U1NqQoyKHlP5sBIxDA/en-us_image_0000002828550149.png?HW-CC-KV=V1&HW-CC-Date=20261205T130454Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5BD9EE04AD879CDE170604E95D1B0E5AD67BC859489436C360AD0C48AC85CBE)
6. The one-tap HUAWEI ID sign-in scope is under review or has not taken effect. **The scope will take effect 24 hours after being approved. You can adjust the system time of the debugging device forward by 24 hours and try again.**
7. After you have obtained the scope, make sure that you set **scope** to **quickLoginAnonymousPhone**. For details, please refer to [App-Side Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login#app-side-development).
  ```
  // Create an authorization request and set parameters.
  const authRequest = new authentication.HuaweiIDProvider().createAuthorizationWithHuaweiIDRequest();
  // To obtain an anonymous mobile number, pass the quickLoginAnonymousPhone scope. You must apply for the one-tap HUAWEI ID sign-in scope beforehand, or error code 1001502014 will be returned.
  authRequest.scopes = ['quickLoginAnonymousPhone'];
  ```
