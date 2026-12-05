---
title: "Heart Rate Variability"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ide-wearable-heart-rate-variability
fileName: ide-wearable-heart-rate-variability
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Heart Rate Variability

This data refers to the heart rate variability data of a user at a certain time point.

Constant in the HarmonyOS SDK: [samplePointHelper.heartRateVariability.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-6)

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Heart rate** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

Field definition: [samplePointHelper.heartRateVariability.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-6)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| heartRateVariabilityRMSSD | Heart rate variability. | number | Yes | Millisecond | (0, 200] |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |
