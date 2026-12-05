---
title: "Blood Pressure"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-blood-pressure
fileName: health-wearable-blood-pressure
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Blood Pressure

This data refers to the blood pressure data of a user at a certain time point.

Constant in the HarmonyOS SDK: [samplePointHelper.bloodPressure.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-1)

This data type is not supported on wearables.

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Blood pressure** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

Field definition: [samplePointHelper.bloodPressure.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-1)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| bloodPressureSystolic | Systolic pressure (the top number). | number | Yes | mmHg | (0, ∞) |
| bloodPressureDiastolic | Diastolic pressure (the bottom number). | number | Yes | mmHg | (0, ∞) |
| sphygmus | Pulse. | number | No | Beats/min | (0, ∞) |
| measurementAnomalyFlag | Measurement exception event. | number | No | - | (0, ∞) The options are as follows: **1**: Normal. **2**: The device is not level with the user's heart. **3**: The user shakes slightly during the measurement. **4**: The user does not rest for 5 minutes or more before the measurement. |
| beforeMeasureActivity | Activity before measurement. | number | No | - | (0, ∞) The options are as follows: **1**: intense exercise **2**: smoking **3**: eating **4**: drinking alcohol **5**: drinking coffee **6**: no activity **7**: after getting up **8**: prepared for bed **100**: custom |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Minute-level | Blood pressure monitors and more |
