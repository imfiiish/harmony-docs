---
title: "Obtaining User Information Associated with a HUAWEI ID"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-huawei-id-retrieval
fileName: develop-huawei-id-retrieval
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > Development Guide > Open Capabilities"
updated: "2026-11-19 02:50:11"
---
# Obtaining User Information Associated with a HUAWEI ID

By integrating the HUAWEI ID sign-in capability built based on [OAuth 2.0](https://oauth.net/2/) and [OpenID Connect](https://openid.net/connect/), an atomic service can easily obtain the identity information of HUAWEI ID users to quickly establish its own user system.

When a user opens an atomic service, the service obtains the user's identity information (UnionID/OpenID) and signs the user in silently, without asking the user to sign in or sign up by tapping the relevant button.

If you want to link a user with a registered account to synchronize historical data assets, you can [request the mobile number](#obtaining-the-mobile-number) from the user.

#### Obtaining the OpenID

Preparations

1. [Configure the signing information and add a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-sign-fingerprints).
2. [Configure the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-client-id).

Call **has.login** to obtain the OpenID. You can also pass the **code** value returned by the **has.login** API when calling the server-side API for [obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token), and then obtain the OpenID by calling the API for [parsing a credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-token-info). **code** returned by **has.login** is the authorization code required during a call of the API for obtaining a user-level credential.

```
has.login({
  success: (res) => {
    console.info('login success', res);
  },
  fail: (err) => {
    console.error('login fail', err);
  },
  complete: (res) => {
    console.info('login complete', res);
  }
});
```

#### Obtaining the Mobile Number

#### Preparations

1. [Configure the signing information and add a fingerprint](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-sign-fingerprints).
2. [Configure the client ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-client-id).
3. [Request scopes](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-permissions).

When your atomic service needs to obtain a user's mobile number, call **button** component and set **open-type** to **getPhoneNumber** to guide the user to complete mobile number authorization.

Ensure that your atomic service meets the mobile number usage requirements specified in the [Regulations on the Scope of Necessary Personal Information for Common Types of Mobile Internet Applications](https://appinchina.co/government-documents/notice-on-issuing-the-regulations-on-the-scope-of-necessary-personal-information-for-common-types-of-mobile-internet-applications/). (Huawei does not assume any responsibility for the content on third-party websites.)

Procedure:

1. Set **open-type** of the [button](https://developer.huawei.com/consumer/en/doc/atomic-references/components-button) component to **getPhoneNumber**. After the user taps the button and grants authorization, obtain the callback information via the **bindgetphonenumber** event.
2. Pass the dynamic token **code** in the **bindgetphonenumber** event callback to your backend, call the server-side API to consume this **code** and obtain the [user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token), and then call the API for [obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone) to obtain the user's mobile number. Each **code** value is valid for 5 minutes and can be consumed only once. The dynamic token **code** in **bindgetphonenumber** is the authorization code required during a call of the API for obtaining a user-level credential.

**code** returned by **getPhoneNumber** is different from that returned by **has.login**. They cannot be used interchangeably.

**Sample code**

```
<!--HXML file-->
<button open-type="getPhoneNumber" bindgetphonenumber="getPhoneNumber">"get phonenumber"</button>
```

```
// JavaScript file
Page({
  getPhoneNumber(e) {
    // Dynamic token
    console.info(e.detail.code);
    // Callback information (returned for both success and failure)
    console.info(e.detail.errMsg);
    // Error code (returned upon failure)
    console.error(e.detail.errno);
  }
});
```

#### Obtaining the Invoice Title

When your atomic service needs to obtain the invoice title of a user, call **has.chooseInvoiceTitle** to open the invoice title selection screen for the user to select or manage the invoice titles.

#### Obtaining the Shipping Address

When your atomic service needs to obtain a user's shipping address, call **has.chooseAddress** to guide the user to add or select a shipping address.

```
has.chooseAddress({
  success: (res) => {
    console.info('chooseAddress success,res', res);
  },
  fail: (err) => {
    console.error('chooseAddress fail', err);
  },
  complete: (res) => {
    console.info('chooseAddress complete', res);
  }
});
```
