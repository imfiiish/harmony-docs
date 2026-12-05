---
title: "Daily Activities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/health-daily-activities-as
fileName: health-daily-activities-as
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Health > Development > Data Types > Sample Data"
updated: "2026-11-19 02:50:34"
---
# Daily Activities

This data records the user's daily activity data in a short period of time.

- Constant in the HarmonyOS SDK: samplePointHelper.dailyActivities.DATA_TYPE

#### Sample Statistics

#### Aggregation Metrics

- Field definition: samplePointHelper.dailyActivities.AggregateFields

| **Field** | Description | Aggregation Metric | **Type** | Unit |
| --- | --- | --- | --- | --- |
| step | Step count. | sum | number | Step |
| calorie | Calories. | sum | number | cal |
| distance | Distance. | sum | number | Meter |
| isIntensity | Whether an activity is of moderate or high intensity. (Data aggregation by day. Matching with the Exercise data of Activity rings in the HUAWEI Health app.) | sum | number | - |
| climbHighAltitude | Altitude difference (positive or negative). | sum | number | Meter |
| isStand | Whether the user stands. (If there is an activity record within an hour, the first minute of the hour is marked as **1**. Data aggregation by day. Matching with the Stand data of Activity rings in the HUAWEI Health app.) | sum | number | - |

#### Data Openness

| Open API | Query Timeliness | Data Source |
| --- | --- | --- |
| [healthStore.aggregateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore#healthstoreaggregatedata) | In 10 minutes | Mobile phones, watches, bands, and so on |
