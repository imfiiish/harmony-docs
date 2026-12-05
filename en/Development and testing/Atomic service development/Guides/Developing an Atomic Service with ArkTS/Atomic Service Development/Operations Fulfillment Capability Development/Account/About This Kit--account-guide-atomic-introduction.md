---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-introduction
fileName: account-guide-atomic-introduction
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account"
updated: "2026-11-19 02:50:17"
---
# About This Kit

#### Use Cases

Account Kit empowers your atomic service with a simple, swift, and secure sign-in mechanism, enabling users to seamlessly sign in using their HUAWEI IDs. Upon user authorization, Account Kit grants your atomic service access to user information, including the avatar, nickname, and mobile number, fostering a deeper understanding of your atomic service's user base.

#### Capabilities

- [Sign-In](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-silent-login): Empower your atomic service with a streamlined sign-in experience that allows users to effortlessly sign in using their HUAWEI IDs.
- [Access to User Information of a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-user-info-overview): Obtain a user's basic information, including the avatar, nickname, mobile number, shipping address, invoice title, and risk level.
- [Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-overview-minorsprotection): Retrieve the youth mode status and age group information for content rating. During the adjustment of youth mode-related settings, parental verification can be added, and also relevant APIs are provided for guiding users to enable or disable the youth mode.

#### Highlights

**Youth mode**

Atomic services can seamlessly integrate with youth mode functionalities, enabling parents to easily activate this mode and foster a responsible digital environment for their children. It has the following advantages:

- **Easy parental control management**: Support centralized control over youth mode access. Simply enable the youth mode on the device, and atomic services will automatically synchronize this status, eliminating the need for repetitive operations within each atomic service. This streamlined approach enhances user experience.
- **Holistic child protection**: Provide comprehensive protection for children through the seamless integration of atomic services and OS functionalities. This holistic approach encompasses a range of protective measures, including age-gated content access control, enhanced privacy control, and screen time management.

#### Sample Code

You can refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/account-kit-samplecode-clientdemo-for-atomicservice-arkts) provided by Account Kit to implement features for your atomic service, such as [sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-silent-login), as well as obtaining information like the [avatar and nickname](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-avatar-nickname-overview), [mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber), [shipping address](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-choose-address), [invoice title](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-select-invoice-title), and [youth mode status](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-overview-minorsprotection).

#### Basic Concepts

- **OpenID**: user ID at the atomic service level, which uniquely identifies a HUAWEI ID in an atomic service. Different atomic services, regardless of whether they belong to the same developer account, will obtain different OpenIDs for the same user.
- **UnionID**: user ID at the developer level, which uniquely identifies a HUAWEI ID under a developer account. If a developer has multiple atomic services, all atomic services under the same developer account will obtain the same UnionID for a specific user.
- **GroupUnionID**: user ID in the account group of an entity, which uniquely identifies a HUAWEI ID in the account group. All atomic services of developers in the same account group will obtain the same GroupUnionID for a specific user.
- **permission**: data or API permission, which can be used to indicate whether an atomic service is allowed to retrieve specific data or call the corresponding API.
- **scopes**: list of scopes, which can be used to obtain user data. By specifying a scope, you can request different types of user data from Account Kit, for example, the avatar (**profile** scope required) and mobile number (**phone** scope required).
- **Authorization code**: Authorization code. After the user signs in with a HUAWEI ID, you can obtain an authorization code by parsing the returned credential. The authorization code can be used to obtain an access token, refresh token, and ID token.
- **Access token**: app-level credential used to access resources that are under permission control. With an access token, you can obtain user information by calling related APIs.
- **ID Token**: user identity credential that carries user information. It is provided by the [OpenID Connect](https://openid.net/specs/openid-connect-core-1_0.html) (OIDC) protocol, which extends OAuth 2.0. After a user successfully signs in with their HUAWEI ID, the returned credentials can be parsed to extract data such as the authorization code and ID token.

#### Constraints

| Capability Provided by Account Kit | Supported Device Type |
| --- | --- |
| [Obtaining the Avatar and Nickname](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-avatar-nickname-overview) | Phones, tablets, and PCs/2-in-1 devices |
| [Obtaining the Mobile Number](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-phonenumber) | Phones, tablets, and PCs/2-in-1 devices |
| [Obtaining the Shipping Address](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-choose-address) | Phones, tablets, and PCs/2-in-1 devices |
| [Obtaining the Invoice Title](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-select-invoice-title) | Phones, tablets, and PCs/2-in-1 devices |
| [Obtaining the Risk Level](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-get-risklevel) | Phones, tablets, and PCs/2-in-1 devices |
| [Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-guide-atomic-overview-minorsprotection) | Phones, tablets, PCs/2-in-1 devices, and TVs |

#### Supported Countries/Regions

For details, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-appendix-support-regions).

#### Emulator Support

This kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- General differences: For details, please refer to Differences Between the Emulator and the Real Device.
- An emulator supports only the sign-in and authorization capabilities of the unified authentication service.
- A wearable device emulator is not supported.
