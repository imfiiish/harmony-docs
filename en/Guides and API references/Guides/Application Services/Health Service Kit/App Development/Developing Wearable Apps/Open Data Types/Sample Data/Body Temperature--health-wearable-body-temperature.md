---
title: "Body Temperature"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-body-temperature
fileName: health-wearable-body-temperature
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Body Temperature

#### Body Temperature

This data refers to a user's body temperature at a certain time point.

Constant in the HarmonyOS SDK: [samplePointHelper.bodyTemperature.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-2)

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Body temperature** on the Console of HUAWEI Developers.

#### Sample Details

**Fields**

- Field definition: samplePointHelper.bodyTemperature.Fields

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| bodyTemperature | Body temperature. | number | Yes | °C | [34, 42] |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Minute-level | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

Field definition: [samplePointHelper.bodyTemperature.AggregateFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#aggregatefields-1)

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| bodyTemperature | Body temperature. | avg \| max \| min \| count | number | °C |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Minute-level | Wearables (smart watches) |

#### Skin Temperature

This data refers to a user's skin temperature at a certain time point.

- Constant in the HarmonyOS SDK: samplePointHelper.skinTemperature.DATA_TYPE

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Body temperature** on the Console of HUAWEI Developers.

#### Sample Details

**Fields**

- Field definition: samplePointHelper.skinTemperature.Fields

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| skinTemperature | Skin temperature. | number | Yes | °C | [20, 42] |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Minute-level | Wearables (smart watches) |

#### Sample Statistics

**Aggregation Metrics**

Field definition: [samplePointHelper.skinTemperature.AggregateFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#aggregatefields-5)

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| skinTemperature | Skin temperature. | avg \| max \| min \| count | number | °C |

**Data Openness**

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | Minute-level | Wearables (smart watches) |
