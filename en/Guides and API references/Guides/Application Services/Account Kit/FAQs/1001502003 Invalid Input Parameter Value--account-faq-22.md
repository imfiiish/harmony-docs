---
title: "1001502003 Invalid Input Parameter Value"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-22
fileName: account-faq-22
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# 1001502003 Invalid Input Parameter Value

**Symptom**

Error code 1001502003 is reported upon an API call, indicating that the input parameter value is invalid.

**Possible causes**

1. **client_id** is not configured or is configured incorrectly.
2. The profile is invalid.
3. In one-tap sign-in scenarios, the passed anonymous mobile number is incorrect or the authorization API ([AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest)) is not called to obtain the anonymous mobile number.
4. Parameter error. For example, neither **scopes** nor **permissions** is passed when the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API is called.

**Solution**

1. Sign in to AppGallery Connect, go to [Development and services](https://developer.huawei.com/consumer/en/service/josp/agc/index.html#/myProject), select the desired project and app, and find the client ID and app ID of the app in the **App information** area on the **General information** tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/l6GYXXLlR6GIDFvNJV5AHw/en-us_image_0000002800110258.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=6DE59D483DB9B6B1F5601D2CA3AA8F6C31B4854CD030781E03A0DAE7A3271A9F)
  - If the values of **Client ID** and **App ID** are different, ensure that the client ID (**client_id**) in the **module.json5** file of the module whose **module type** is **entry** is correctly set by referring to [Configuring the Client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).
  - If the values of **Client ID** and **App ID** are the same, it is unnecessary to configure **client_id**.
2. Request a new profile in AppGallery Connect and sign your app again. During the debugging phase, [request a debug profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-debug-profile-0000002248181278) and manually re-sign your app. During the release phase, [request a release profile](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-release-profile-0000002248341090) and manually re-sign your app.
3. Obtain the anonymous mobile number by calling the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API and then use it as an input parameter for the one-tap sign-in API.
4. Ensure that the parameters related to [authentication](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication) are correctly set.
