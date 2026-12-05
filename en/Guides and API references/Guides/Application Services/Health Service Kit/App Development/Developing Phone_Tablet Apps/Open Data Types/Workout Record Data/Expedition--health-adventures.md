---
title: "Expedition"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-adventures
fileName: health-adventures
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Expedition

The following table lists the types of expedition records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.adventures.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-1) | Expedition. | Selected professional watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.adventures.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | Yes |
| step | Step count statistics. | [StepSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#stepsummary) | No |
| cadence | Cadence statistics. | [CadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadencesummary) | No |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.adventures.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| markPoint | Marker sampling details. | [MarkPoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#markpoint)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |
