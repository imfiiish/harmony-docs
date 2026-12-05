---
title: "Heart Rate"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-heart-rate
fileName: health-wearable-heart-rate
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Heart Rate

#### Dynamic Heart Rate

This data records dynamic heart rates of a user within a period of time.

- Constant in the HarmonyOS SDK: samplePointHelper.heartRate.DATA_TYPE

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Heart rate** on the Console of HUAWEI Developers.

#### Sample Details

**Fields**

Field definition: [samplePointHelper.heartRate.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-5)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| bpm | Heart rate. | number | Yes | Beats/min | [0, ∞) |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

- Field definition: samplePointHelper.heartRate.AggregateFields

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| bpm | Heart rate. | max \| min \| last | number | Beats/min |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Hourly | Wearables (smart watches) |

#### Resting Heart Rate

This data records the resting heart rate of a user at a certain time point when the user is awake and resting.

Constant in the HarmonyOS SDK: [samplePointHelper.restingHeartRate.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-8)

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Heart rate** on the Console of HUAWEI Developers.

#### Sample Details

**Fields**

Field definition: [samplePointHelper.restingHeartRate.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-8)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| restBpm | Resting heart rate. | number | Yes | Beats/min | [0, ∞) |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

Field definition: [samplePointHelper.restingHeartRate.AggregateFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#aggregatefields-4)

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| restBpm | Resting heart rate. | last | number | Beats/min |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Hourly | Wearables (smart watches) |
