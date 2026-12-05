---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/account-atomic-personal-data
fileName: account-atomic-personal-data
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Operations Fulfillment Capability Development > Account"
updated: "2026-11-19 02:50:23"
---
# Personal Data Processing Information

In personal data processing, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Huawei
- Guidance for you to help the end user control personal data

#### List of personal data processed by Huawei

Last modified: December 18, 2025

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| Account information | After a user authorizes an atomic service to use their HUAWEI ID for sign-in, the atomic service can obtain HUAWEI ID–associated user information, including the avatar, nickname, age group, and other personal information. | This information will be deleted when the user deregisters their HUAWEI ID. |
| Contact method | After a user authorizes an atomic service to use their HUAWEI ID for sign-in, the atomic service can obtain HUAWEI ID–associated contact information, including the mobile number and email address. | This information will be deleted when the user deregisters their HUAWEI ID. |
| Invoice title information | When a user wants to obtain the invoice title in an atomic service, the atomic service can obtain the invoice title from the HUAWEI ID–associated information after user authorization. | This information will be deleted when the user deregisters their HUAWEI ID. |
| Address information | When a user wants to obtain the shipping address in an atomic service, the atomic service can obtain the shipping address from the HUAWEI ID–associated information after user authorization. | This information will be deleted when the user deregisters their HUAWEI ID. |

#### Guidance for you to help the end user control personal data

You need to provide required data subject rights for obtaining user data through Account Kit APIs. For details about users' personal data stored by Account Kit, please refer to [Statement About HUAWEI ID and Privacy](https://legal.cloud.huawei.com/legal/id/privacy-statement.htm?code=CN&language=en-us).
