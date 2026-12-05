---
title: "SpO2"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-blood-oxygen
fileName: health-wearable-blood-oxygen
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# SpO2

This data refers to a user's instantaneous SpO2 level. Each piece of data records the SpO2 level at a certain time point. Data records cannot overlap. The start time of the next data record must be later than or equal to the end time of the previous data record.

- Constant in the HarmonyOS SDK: samplePointHelper.bloodOxygenSaturation.DATA_TYPE

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **SpO2** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

- Field definition: samplePointHelper.bloodOxygenSaturation.Fields

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| spo2 | SpO2. | number | Yes | % | (0, 100] |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

Field definition: [samplePointHelper.bloodOxygenSaturation.AggregateFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#aggregatefields)

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| spo2 | SpO2. | avg \| max \| min \| last | number | % |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Hourly | Wearables (smart watches) |
