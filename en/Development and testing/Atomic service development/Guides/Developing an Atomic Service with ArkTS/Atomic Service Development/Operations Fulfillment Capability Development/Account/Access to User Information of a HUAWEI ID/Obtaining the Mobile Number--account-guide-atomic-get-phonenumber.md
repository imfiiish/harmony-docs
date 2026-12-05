---
title: "Obtaining the Mobile Number"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber
fileName: account-guide-atomic-get-phonenumber
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account > Access to User Information of a HUAWEI ID"
updated: "2026-11-19 02:50:28"
---
# Obtaining the Mobile Number

#### Use Cases

An atomic service can call the [Quick Mobile Number Verification Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-getphonenumber) of Scenario Fusion Kit to apply for mobile number authorization. The **Button** component implements the mobile number authorization and quick verification capabilities of Account Kit. After obtaining the user's consent, the atomic service can obtain the mobile number to provide services for the user.

The mobile number that a user associates with their HUAWEI ID or newly adds will be verified. **The verification is not necessarily in real time and requires user authorization only for the first time.**

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/Q4-6xj2NRxWX5On6bfi5iw/en-us_image_0000002787027460.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=06AC62BC824011DFABEE2824DBCFDB29CDAF6A9A41E3E72520AD671EB59A8F0D)

#### Constraints

1. Ensure that your atomic service meets the mobile number usage requirement in the [Regulations on the Scope of Necessary Personal Information for Common Types of Mobile Internet Applications](https://appinchina.co/government-documents/notice-on-issuing-the-regulations-on-the-scope-of-necessary-personal-information-for-common-types-of-mobile-internet-applications/). (Huawei does not assume any responsibility for the content on third-party websites.)
2. This capability cannot be used to obtain the mobile number of a child account.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/4tTPSorsSXGqHRW-1OMo0Q/en-us_image_0000002816266855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130653Z&HW-CC-Expire=31536000000&HW-CC-Sign=0C45F029D9F6C7CA26656424D64040947ABB7264D0BB431EC154F8072C67F2BE)

Process description:

1. An atomic service calls the **Button** component of Scenario Fusion Kit and sets **openType** to **GET_PHONE_NUMBER**. If the atomic service already gets user authorization, the authorization code is directly returned. Otherwise, the authorization screen is displayed. After user authorization is obtained, the authorization code is returned.
2. The atomic service sends the authorization code to its server. Then, the atomic service server uses the client ID, client secret, and authorization code to obtain an access token from the Account Kit server, and uses the access token to request user information.
3. The atomic service obtains the mobile number, UnionID, and OpenID from the user information.

#### Prerequisites

1. Before starting development, make sure that you have completed necessary preparations.

- Configure signing information and add a fingerprint. Otherwise, error [1001500001](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq#section1001500001-fingerprint-certificate-verification-failure) will be returned, indicating that the atomic service's certificate fingerprint fails the verification.
- Request the scope for obtaining a user's mobile number. Otherwise, error [1001502014](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-faq#section1001502014-necessary-scopes-or-permissions-not-requested) will be returned, indicating that necessary scopes or permissions are not requested.

1. Make sure that a HUAWEI ID has signed in on the device. If not, show the sign-in screen.

#### Development Procedure

#### Atomic Service–Side Development

For details about atomic service–side development, see [Quick Mobile Number Verification Button](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-getphonenumber) of Scenario Fusion Kit.

#### Server Development

1. The atomic service server uses the client ID, client secret, and authorization code to call the [API for obtaining a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-user-token#prototype) to request an access token and a refresh token from the Account Kit server.
  The client secret, access token, and refresh token must be stored on the atomic service server instead of within the atomic service. Otherwise, security risks such as data disclosure may occur.
2. The atomic service server uses the access token to call the [API for obtaining user information](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone#prototype), and retrieves the user's mobile number, UnionID, and OpenID from the obtained user information.
  **Processing after an access token has expired:**
  An access token is valid for only 60 minutes. When an access token has expired or is about to expire (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-get-user-info-get-phone#http-response-codes)), request a new access token from the Account Kit server using a refresh token (valid for 180 days) through the API for [refreshing a user-level credential](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#prototype).
  1. When the access token has expired, if your atomic service does not use the refresh token to request a new access token from the Account Kit server, the authorization of the signed-in HUAWEI ID will become invalid. As a result, functions that rely on the expired access token will be unavailable.
  2. If the access token becomes invalid abnormally (for example, the password is changed, the HUAWEI ID is signed out, or a device is removed from the list of devices already signed in with the HUAWEI ID), the atomic service can call the authorization API again to request user authorization for obtaining an authorization code, and use it to get a new access token from the Account Kit server.
  **Processing after a refresh token has expired:**
  A refresh token is valid for 180 days. When a refresh token has expired (as indicated by the returned [REST API error code](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-obtain-refresh-token#http-response-codes)), the atomic service server needs to notify the atomic service to call the authorization API again to request user authorization.
