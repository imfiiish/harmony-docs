---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/huks-personal-data-processing-notice
fileName: huks-personal-data-processing-notice
lang: en
section: "Guides and API references > Guides > System > Security > Universal Keystore Kit"
updated: "2026-12-02 11:52:48"
---
# Personal Data Processing Information

Huawei is a data processor, but not a data controller. The purpose and method of using data are determined by developers.

In personal data processing, Huawei serves as the end user data processor, and you (the developer) serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Huawei
- Guidance for you to help the end user control personal data

#### List of Personal Data Processed by Huawei

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| **Identity information** | When calling a signature API, add the **HuksSecureSignType** parameter to the ArkTs API and set it to [HUKS_SECURE_SIGN_WITH_AUTHINFO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-huks#hukssecuresigntype9), or add the **HuksSecureSignType** parameter to the NDK API and set it to [OH_HUKS_SECURE_SIGN_WITH_AUTHINFO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-huks-api-h). The HUKS adds identity information to the data to be signed, signs the data, and returns the identity information to you. You need to describe the purpose, retention policy, and destruction method of the identity information in the privacy statement. | You need to supplement the privacy statement based on the actual situation. |

#### Guidance for You to Help the End User Control Personal Data

You need to provide required data subject rights for obtaining user data through HUKS.
