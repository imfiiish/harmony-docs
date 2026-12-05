---
title: "What Should I Do If the Avatar and Nickname Cannot Be Obtained?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-8
fileName: account-faq-8
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > FAQs"
updated: "2026-12-02 11:49:19"
---
# What Should I Do If the Avatar and Nickname Cannot Be Obtained?

1. Make sure that the **profile** scope is properly passed in the call to the [AuthorizationWithHuaweiIDRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#authorizationwithhuaweiidrequest) API for obtaining **authorizationCode**.
  ```
  import { authentication } from '@kit.AccountKit';
  
  // Create an authorization request and set parameters.
  const authRequest = new authentication.HuaweiIDProvider().createAuthorizationWithHuaweiIDRequest();
  // To obtain the avatar and nickname, pass the following scope:
  authRequest.scopes = ['profile'];
  // For server-side development, pass the following permission to obtain authorizationCode:
  authRequest.permissions = ['serviceauthcode'];
  ```
2. Make sure that the authorization code obtained through the [AuthenticationController.executeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-authentication#executerequest-1) API is within its 5-minute validity period.
3. Make sure that the [API for obtaining the avatar and nickname](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar) is called from the Huawei's Account Kit server.
