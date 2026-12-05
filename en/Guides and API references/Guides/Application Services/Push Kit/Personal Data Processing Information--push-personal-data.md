---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-personal-data
fileName: push-personal-data
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit"
updated: "2026-12-02 11:48:23"
---
# Personal Data Processing Information

In personal data processing of Push Kit, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Push Kit
- Guidance for you to help the end user control personal data

#### List of Personal Data Processed by Push Kit

Last modified: June 3, 2024

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| Device identifier (push token) | To push app messages to target devices. | A device identifier can be stored on the server for up to 15 days. |
| Basic app information | To push app messages to target devices. | Basic app information can be stored on the server for up to six months. |
| AAID | To apply for a push token. | The data is not stored. |
| App message | To cache an app message that cannot arrive at the device when the device is offline for later delivery again. | An app message can be stored on the server for up to 15 days. |

The aforementioned personal data will be uploaded to the Huawei server through a secure transmission channel for processing. Before calling a Push Kit API, ensure that the user agrees to the privacy statement of your app.

#### Guidance for You to Help the End User Control Personal Data

- How to clear the end user's personal data
  Device identifiers can be stored for up to 15 days, and basic app information can be stored for up to six months. The data is automatically deleted from the server once the retention period expires.
