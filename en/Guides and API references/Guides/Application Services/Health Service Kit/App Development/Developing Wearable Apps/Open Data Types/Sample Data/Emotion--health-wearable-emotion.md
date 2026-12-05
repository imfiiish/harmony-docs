---
title: "Emotion"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-emotion
fileName: health-wearable-emotion
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Sample Data"
updated: "2026-12-02 11:49:41"
---
# Emotion

This data refers to the emotion data of a user at a certain time point.

Constant in the HarmonyOS SDK: [samplePointHelper.emotion.DATA_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#constant-4)

#### OAuth Scope

To apply for the required scopes, go to **Health data** > **Emotion** on the Console of HUAWEI Developers.

#### Sample Details

#### Fields

Field definition: [samplePointHelper.emotion.Fields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-samplepointhelper#fields-4)

| **Field** | Description | **Type** | Mandatory | Unit | Value Range |
| --- | --- | --- | --- | --- | --- |
| emotionStatus | Emotion status. | number | Yes | - | [0, 100) Currently, the HUAWEI Health app only displays the following values: **1**: unpleasant **2**: neutral **3**: pleasant |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata) | Hourly | Wearables (smart watches) |
