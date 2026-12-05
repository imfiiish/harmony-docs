---
title: "Outdoor Running"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-running
fileName: health-litewearable-running
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Outdoor Running

This type of data is open starting from API version 26.0.1.

The following table lists the types of outdoor running records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.running.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-14) | Outdoor running. | Lite wearables (sports watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.running.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-13)

| **Field** | Description | Type | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
| heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
| trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
| trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
| recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |
| speed | Speed statistics. | [SpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#speedsummary) | Yes |
| cadence | Cadence statistics. | [CadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#cadencesummary) | Yes |
| step | Step count statistics. | [StepSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#stepsummary) | Yes |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | Yes |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | Yes |
| analogPower | Virtual power statistics. | [AnalogPowerSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#analogpowersummary) | No |
| runningForm | Running form statistics. | [RunningFormSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#runningformsummary) | No |
| runPaceZone | Pace zone statistics. | [RunPaceZoneSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#runpacezonesummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.running.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-13)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
