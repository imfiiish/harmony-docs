---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-quick-login-overview
fileName: account-quick-login-overview
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Sign-In"
updated: "2026-12-02 11:48:26"
---
# Overview

Account Kit provides multiple sign-in methods, including [one-tap sign-in with a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login), [sign-in with a HUAWEI ID (mobile number not obtained)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-unionid-login-button), and [silent sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-silent-login). One-tap sign-in with a HUAWEI ID is **available only to enterprise developers**. Sign-in with a HUAWEI ID and silent sign-in are **available to both enterprise and individual developers**. You can choose to implement one or more sign-in methods as needed.

#### Basic Concepts

HUAWEI ID user identifiers include UnionID and OpenID. For details about the formats of the identifiers, please refer to [Formats of OpenID and UnionID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-faq-9). The table below lists their definitions and use cases.

| Item | UnionID | OpenID |
| --- | --- | --- |
| Definition | A UnionID is the unique identifier of a HUAWEI ID under a developer account. If a developer has multiple HarmonyOS apps, these apps will obtain the same UnionID for a specific user. | An OpenID is the unique identifier of a HUAWEI ID user in a HarmonyOS app. Different HarmonyOS apps (regardless of whether they are under the same developer account) use different OpenIDs. |
| Use case | To uniquely identify a user under the same developer account, **UnionID is recommended.** | To uniquely identify a user within the same app, you can use OpenID. |

When developing HarmonyOS apps, you need to consider whether the data of the same user can be shared between non-HarmonyOS apps and HarmonyOS apps. If you previously used OpenID to associate user data within non-HarmonyOS apps, it is recommended that you switch to UnionID to ensure that your users can inherit their data from earlier versions after using HarmonyOS apps. For details about how to make the switch, see [Obtaining the UnionID Through the OpenID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-unionid).

#### Use Cases

- **Obtaining the mobile number and UnionID for sign-in, that is, one-tap sign-in with a HUAWEI ID**
  This capability is recommended when an app needs to obtain both the mobile number and the UnionID. With just one tap, the app can obtain the **mobile number** and **UnionID** of a user. After obtaining the two items from the user, the app can **use them to associate users with its own account system**. This capability is available only to enterprise developers. For individual developers, only sign-in with a HUAWEI ID (mobile number not obtained) and silent sign-in are supported.
- **Signing in with a HUAWEI ID**
  Use this method if only the UnionID needs to be obtained. After obtaining the user's UnionID, the app can **associate it with the app's existing user system**.
- **Silently signing in**
  In scenarios such as app reinstallation or device change, the app can use the silent sign-in method provided by Account Kit to obtain the user's UnionID without requiring the user to tap the sign-in/sign-up button.
- **Subscribing to HUAWEI ID sign-in/sign-out events**
  When an app needs to sign the user in or out along with the status of a HUAWEI ID on a device, the app can subscribe to HUAWEI ID sign-in and sign-out events. For details, see [HUAWEI ID Sign-in/Sign-out Event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-notification-events#event-description).
