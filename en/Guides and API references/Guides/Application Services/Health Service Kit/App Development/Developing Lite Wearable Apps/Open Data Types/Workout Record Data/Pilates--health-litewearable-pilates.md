---
title: "Pilates"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-pilates
fileName: health-litewearable-pilates
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Pilates

This type of data is open starting from API version 26.0.1.

The following table lists the types of pilates records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.pilates.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-15) | Pilates. | Lite wearables (sports watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.pilates.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-14)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
| heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
| trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
| trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
| recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.pilates.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-14)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
