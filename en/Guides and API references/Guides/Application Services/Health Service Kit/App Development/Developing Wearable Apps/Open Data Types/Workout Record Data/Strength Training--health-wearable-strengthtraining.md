---
title: "Strength Training"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-strengthtraining
fileName: health-wearable-strengthtraining
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Strength Training

This type of data is open starting from API version 26.0.1.

The following table lists the types of strength training records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.strengthTraining.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-40) | Strength training. | Wearables (smart watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.strengthTraining.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-39)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
| heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
| trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
| trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
| recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
| trainingVolume | Training volume statistics. | [TrainingVolumeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingvolumesummary) | No |
| rpe | RPE statistics. | [RpeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#rpesummary) | No |
| actions | Training action statistics. | [ActionsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#actionssummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.strengthTraining.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-39)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
