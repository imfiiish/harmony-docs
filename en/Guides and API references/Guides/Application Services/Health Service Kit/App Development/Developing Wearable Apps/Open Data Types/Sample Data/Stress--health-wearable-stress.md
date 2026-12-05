---
title: "Stress"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-stress
fileName: health-wearable-stress
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Stress

This data record captures the user's stress level at a specific moment, with each entry representing the stress state at that timestamp.

- Constant in the HarmonyOS SDK: samplePointHelper.stress.DATA_TYPE

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Stress** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

- Field definition: samplePointHelper.stress.Fields

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| stressScore | Stress score. | number | Yes | - | [1, 99] |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

- Field definition: samplePointHelper.stress.AggregateFields

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| stressScore | Stress score. | avg \| max \| min \| last \| count | number | - |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Hourly | Wearables (smart watches) |
