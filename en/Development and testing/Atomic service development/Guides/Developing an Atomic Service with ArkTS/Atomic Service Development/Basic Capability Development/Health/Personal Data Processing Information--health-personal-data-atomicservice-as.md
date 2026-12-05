---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-personal-data-atomicservice-as
fileName: health-personal-data-atomicservice-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health"
updated: "2026-11-19 02:50:22"
---
# Personal Data Processing Information

Huawei is a data processor, not a data controller. The purpose and method of data use are determined by users.

In personal data processing of Health Service Kit, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Huawei
- Guidance for you to help the end user control personal data

#### List of Personal Data Processed by Huawei

| Personal data | Processing Purpose | Retention Period |
| --- | --- | --- |
| Fitness data: daily activities (steps, calories, distance, moderate-to-vigorous activity, ascent, and active hours) | Health Service Kit provides a platform for users to store and share their data, but does not proactively process any user data. All data displays and health and fitness services are provided for users by you. The data originates from the HUAWEI Health app and third-party services, is stored in the local database of Health Service Kit, and is synchronized to the cloud through device-cloud synchronization. | After a user deletes their HUAWEI ID, their personal data will be deleted. |
| HUAWEI ID | To identify the end user when their HUAWEI ID is bound to a third-party service. | After a user deletes their HUAWEI ID, their personal data will be deleted. |

#### Guidance for You to Help the End User Control Personal Data

**How to Clear the End User's Personal Data**

The end user can delete their personal data by deleting their HUAWEI ID, which will delete all associated personal data under their HUAWEI ID.
