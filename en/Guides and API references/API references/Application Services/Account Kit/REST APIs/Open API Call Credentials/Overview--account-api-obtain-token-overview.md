---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-token-overview
fileName: account-api-obtain-token-overview
lang: en
section: "Guides and API references > API references > Application Services > Account Kit > REST APIs > Open API Call Credentials"
updated: "2026-12-02 11:55:07"
---
# Overview

Credentials are essential for calling various open APIs of Account Kit. They play a critical role in identity verification, permission validation, data security, and more.

#### Use Cases

- **Obtaining a user-level credential**
  After user sign-in and authorization, your app can obtain a user-level access token using the authorization code. This token enables access to restricted Account Kit APIs, such as the API for [obtaining the avatar and nickname from user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-nickname-and-avatar) and API for [obtaining the risk level](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-getuserrisklevel).
- **Refreshing a user-level credential**
  An access token refresh mechanism is provided, allowing your app to periodically refresh the user-level access token to avoid interruptions in API calls.
- **Parsing a credential**
  A credential parsing capability is provided, allowing your app to obtain key information such as client ID, user identity, and validity period.
- **Revoking authorization for a user-level credential**
  This API can be used when the user proactively revokes authorization or when your app needs to terminate associated services.
- **Obtaining an app-level credential**
  The access token (app-level credential) obtained through the client ID and client secret of your app can be used to call the app-level restricted APIs, such as the API for [obtaining a UnionID through an OpenID](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-unionid).
- **Scanning to authorize**
  - **Obtaining QR code information**
    In the scenario of [sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-authorize-by-qrcode), your app calls this API to obtain the QR code information and then generates a QR code for users to scan for authorization and sign-in.
  - **Obtaining a user-level credential**
    In the scenario of [sign-in after authorization by QR code scanning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-authorize-by-qrcode), the app server polls this API with a device code to obtain an access token, a refresh token, and an ID token.
