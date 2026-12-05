---
title: "Height"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-height
fileName: health-height
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Height

This data refers to the height data of a user at a certain time point.

Constant in the HarmonyOS SDK: [samplePointHelper.height.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-7)

This data type is not supported on wearables.

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Body fat** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

Field definition: [samplePointHelper.height.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-7)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| height | Height. | number | Yes | cm | - |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Personal information in the HUAWEI Health app |
