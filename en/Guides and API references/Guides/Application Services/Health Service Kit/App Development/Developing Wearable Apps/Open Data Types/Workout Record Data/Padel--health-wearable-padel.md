---
title: "Padel"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-padel
fileName: health-wearable-padel
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Padel

This type of data is open starting from API version 26.0.1.

The following table lists the types of padel records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.padel.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-37) | Padel. | Wearables (smart watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.padel.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-36)

| **Field** | Description | Type | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
| heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
| trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
| trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
| recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
| serve | Serve statistics. | [ServeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#servesummary) | No |
| swingSpeed | Swing speed statistics. | [SwingSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#swingspeedsummary) | No |
| padelFeature | Padel feature statistics. | [PadelFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#padelfeature) | No |
| techStats | Technical data statistics. | [TechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#techstatssummary) | No |
| scoreStats | Score statistics. | [ScoreStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#scorestatssummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.padel.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-36)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
