---
title: "Usage of Device Identifiers"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-security/bpta-recommended-use-of-device-id
fileName: bpta-recommended-use-of-device-id
lang: en
section: "Best practices > Application Security > Application Security"
updated: "2026-11-23 13:52:45"
---
# Usage of Device Identifiers

#### Overview

A device identifier is a code or symbol used to uniquely identify a device, similar to an ID card for people. In mobile application development, device identifiers play an important role. They are key to accurately identifying devices and can be used for analyzing user behavior, pushing information, and providing personalized services. To ensure user data security and compliance, you are advised to comply with relevant privacy policies and regulations and use device identifiers that can be reset by users during development. HarmonyOS provides three types of device identifiers that can be reset:

- Open Device Identifier (ODID): uniquely identifies the applications of the same developer running on a device.
- Open Anonymous Device ID (OAID): generally used for ad tracking. It can be used to provide personalized ads for users while protecting their privacy.
- Anonymous Application Identifier (AAID): identifies an application running on a device. It is used for pushing applications.

When using a device ID, you need to consider its features, reset rules, and whether user consent is required. The following table outlines the details.

| Device Identifier | Features | Reset Rules | Require User Authorization |
| --- | --- | --- | --- |
| ODID | The applications from the same developer on a device have the same ODID.The applications from different developers on a device have different ODIDs.The applications from the same developer on different devices have different ODIDs.The applications from different developers on different devices have different ODIDs. | The device is restored to its factory settings.All the applications from the same developer are uninstalled and reinstalled on a device. | No |
| OAID | The OAIDs obtained by different applications on the same device are the same.The OAID obtained varies depending on the setting of the activity tracking permission. If this permission is enabled, the application obtains a valid OAID that is not all zeros. If the permission is disabled, the application obtains an all-zero OAID.An OAID is generated when any application on the device has the ohos.permission.APP_TRACKING_CONSENT permission for the first time. | The device is restored to its factory settings.The user resets the OAID as follows: Choose **Settings** > **Privacy & security** > **Activity tracking**, toggle off **Allow all apps to track**, and then toggle on the activity tracking switch for any application. | Yes (To call **getOAID()**, the application must have the ohos.permission.APP_TRACKING_CONSENT permission and obtain user authorization (enabled by default).) |
| AAID | An AAID is not associated with any existing identifiers. Besides, each application can only access its own AAID.The applications from the same developer on a device have different AAIDs.The applications from different developers on a device have different AAIDs.The applications from the same developer on different devices have different AAIDs.The applications from different developers on different devices have different AAIDs. | The application is uninstalled and reinstalled.The application calls the API for deleting the AAID.The device is restored to its factory settings.The user clears application data. | No |

#### Use cases

The following provides common use cases of device identifiers.

#### Security and Anti-fraud

**Scenarios**

- When a user attempts to log in to an application on a new device, identity authentication is required for security purposes.
- To prevent unauthorized access, account login is denied when an incorrect password is entered.
- When a user's account is accessed from an unusual location, the system needs to trigger identity verification to prevent account theft and fraud.

**Recommended Solution**

For the initial login of a user account, bind the account and an ODID or AAID to enhance device association verification. When the account logs in again, the system can quickly identify the login device, thereby swiftly determining the user's identity and the device legitimacy. The procedure is as follows:

- If the device identifiers are inconsistent, trigger an identity authentication to ensure account security.
- If the number of consecutive incorrect password attempts reaches the maximum on a device, lock the device to prevent further attempts.
- In scenarios with high security requirements, such as finance, device IDs can be combined with geographical locations. If the geographical location changes greatly, sensitive operations of the account can be temporarily frozen.

Besides, use [DeviceVerify](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-deviceverify-develop) to obtain the application status based on the device token. Based on the application status returned by the Device Security server, the system can determine whether the application is installed on the device for the first time or whether the user has obtained coupons on the device.

#### Data Analysis and Marketing

**Scenarios**

The advertising service platform needs to record user interactions with the ads on the devices, for example, the ad exposure time (the duration the ad is shown on the device screen), whether the user tapped the ad, and the time the user stayed on the ad's landing page.

**Recommended Solution**

You can use OAIDs to associate the devices and user behavior data collected, and analyze the advertisement preferences of device users. For instance, if a device associated with an OAID frequently engages with game ads and shows a high conversion rate (like downloading the game or making in-app purchases), that OAID can be identified as a user interested in game ads. Then the advertising service platform can select the proper time and mode for marketing and promotion based on users' ad preferences. HarmonyOS also provides [Ads Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ads-kit-guide), which allows targeted ads to be delivered to users based on OAIDs.

#### Cross-Application Data Integration

**Scenarios**

Data integration is a process of collecting, sorting, converting, and loading data from different data sources to a new data source, providing a unified data view for developers. When developing applications, you may need to analyze the behavior habits and preferences of users in different applications.

**Recommended Solution**

The applications from the same developer on a device have the same ODID. Therefore, you are advised to use ODIDs for cross-app data tracking to implement targeted optimization and improvement.

#### Summary

This topic outlines the features and reset rules of ODIDs, OAIDs, and AAIDs, and provides solutions for using these device identifiers in difference scenarios.

- You can bind accounts, ODIDs or AAIDs, and devices to ensure account security.
- You can provide personalized ads or perform ad conversion analysis by using the capability of obtaining and resetting OAIDs.
- AAIDs exist only in application installation period and have better privacy attributes than device-level hardware IDs.

#### Sample Code

- Obtaining Device IDs
