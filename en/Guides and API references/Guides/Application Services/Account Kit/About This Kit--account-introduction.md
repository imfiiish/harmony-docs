---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-introduction
fileName: account-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit"
updated: "2026-12-02 11:48:08"
---
# About This Kit

#### Use Cases

Account Kit empowers your app with a simple, swift, and secure sign-in mechanism, enabling users to seamlessly sign in using their HUAWEI IDs. Upon user authorization, Account Kit grants your app access to user information, including the avatar, nickname, and mobile number, fostering a deeper understanding of your app's user base.

#### Functions

- [Sign-In](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-quick-login-overview): Empower your app with a streamlined sign-in experience that allows users to effortlessly sign in using their HUAWEI IDs.
- [Access to User Information of a HUAWEI ID](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-user-info-overview): Obtain a user's basic information, including the avatar, nickname, mobile number, shipping address, invoice title, and risk level.
- [Youth Mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-overview-minorsprotection): Retrieve the youth mode status and age group information for content rating. During the adjustment of youth mode–related settings, parental verification can be added, and also relevant APIs are provided for guiding users to enable or disable the youth mode. (Youth mode is also known as minor mode, which is intended for minors.)

#### Highlights

**One-tap sign-in**

With Account Kit's one-tap sign-in, apps can easily acquire users' authorization on their mobile numbers and streamline the sign-in process. This feature empowers apps to build their own user system or integrate with an existing one. Here are the advantages of this feature:

- **Effortless sign-in**: achieves seamless sign-in with mobile number authorization simply after one tap, offering users a convenient and smooth sign-in experience.
- **Seamless cross-device experience**: delivers consistent sign-in experiences across phones, tablets, PCs/2-in-1 devices, and TVs, ensuring the continuity of user data assets across devices.
- **Enhanced efficiency**: eliminates the need for separate SDK integration, reducing development and operational costs for you.

**Youth mode**

Apps can seamlessly integrate with youth mode functionalities, enabling parents to easily activate this mode and foster a responsible digital environment for their children. More highlights of this feature are listed as follows:

- **Easy parental control management**: supports centralized control over youth mode access. Simply enable the youth mode on the device, and apps will automatically synchronize this status, eliminating the need for repetitive operations within each app. This streamlined approach enhances user experience.
- **Holistic child protection**: provides comprehensive protection for children through the seamless integration of apps and OS functionalities. This holistic approach encompasses a range of protective measures, including age-gated content access control, enhanced privacy control, and screen time management.

#### Sample Code

You can refer to the [sample code](https://gitcode.com/HarmonyOS_Samples/accountkit-samplecode-clientdemo-arkts) provided by Account Kit to implement functions such as [one-tap HUAWEI ID sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-phone-unionid-login) and [silent sign-in](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-silent-login), as well as [obtaining the avatar and nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname), [obtaining the mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber), [obtaining the shipping address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev), [obtaining the invoice title](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-select-invoice-title), and [configuring youth mode status settings](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-overview-minorsprotection).

#### Constraints

| Capability Provided by Account Kit | Supported Device Type |
| --- | --- |
| [Obtaining the avatar and nickname](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-avatar-nickname) | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| [Obtaining the mobile number](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-phonenumber) | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| [Obtaining the shipping address](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-choose-address-dev) | Phones, tablets, PCs/2-in-1 devices, and TVs |
| [Obtaining the invoice title](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-select-invoice-title) | Phones, tablets, and PCs/2-in-1 devices |
| [Obtaining the risk level](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-introduction) | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| [Obtaining the real-name age group](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-realname-age) | Phones, tablets, PCs/2-in-1 devices, wearables, and TVs |
| [Youth mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-overview-minorsprotection) | Phones, tablets, PCs/2-in-1 devices, and TVs |
| [Sign-in button component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-huawei-id-button#loginwithhuaweiidbutton) | Phones, tablets, PCs/2-in-1 devices, and TVs |
| [Sign-in panel component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-loginpanel#loginpanel) | Phones, tablets, PCs/2-in-1 devices, and TVs |

#### Supported Countries/Regions

For details, please refer to [Supported Countries/Regions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-appendix-support-regions).

#### Emulator Support

This kit supports the Emulator, but there are some differences in feature support between real devices and the Emulator:

- General differences: For details, please refer to Differences Between the Emulator and the Real Device.
- The Emulator supports only the sign-in and authorization capabilities of the unified authentication service, as well as the HUAWEI ID sign-in button component.
- No wearable emulator is supported.
