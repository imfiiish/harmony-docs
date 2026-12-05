---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-overview
fileName: account-api-get-user-info-overview
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Obtaining User Information"
updated: "2026-12-02 11:55:07"
---
# Overview

Account Kit provides capabilities to streamline identity verification and user information retrieval. You can leverage its capabilities to guide users in entering and managing related information and completing the authorization process. After authorization, you can obtain credentials and call relevant APIs to retrieve user information from the Account Kit server.

#### Use Cases

- **Obtaining the UnionID/OpenID and mobile number bound to a HUAWEI ID with one-tap sign-in**
  You can quickly obtain a user's UnionID/OpenID and mobile number through their HUAWEI ID, enabling sign-in with minimal efforts while **maintaining association with the app's own account system**. For details, please refer to [Obtaining the UnionID/OpenID and Mobile Number Bound to a HUAWEI ID with One-Tap Sign-In](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-quicklogin-by-code).
- **Obtaining HUAWEI ID user information: avatar and nickname**
  After a user grants authorization for your app to obtain the avatar and nickname information, the app server calls the relevant API provided by the Account Kit server to retrieve this information and complete the personal information in your app. For details, please refer to [Obtaining HUAWEI ID User Information: Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar).
- **Obtaining HUAWEI ID user information: mobile number**
  After a user grants authorization for your app to obtain their mobile number, the app server calls the relevant API provided by the Account Kit server to retrieve the mobile number and complete the personal information in your app. For details, please refer to [Obtaining HUAWEI ID User Information: Mobile Number](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone).
- **Obtaining a user's risk level**
  If your app needs to retrieve a user's risk level after the user signs in, the app server can call the relevant API provided by the Account Kit server. For details, please refer to [Obtaining the Risk Level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel).
