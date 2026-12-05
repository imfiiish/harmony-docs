---
title: "Outdoor Running"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-running
fileName: health-wearable-running
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Outdoor Running

This type of data is open starting from API version 5.1.1(19).

The following table lists the types of outdoor running records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.running.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-22) | Outdoor running. | Wearables (smart watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.running.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-21)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| speed | Speed statistics. | [SpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speedsummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
| trainingLoad | Training load statistics. **Since:** 26.0.1 | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
| trainingStress | Training stress statistics. **Since:** 26.0.1 | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
| recoveryTime | Recovery time statistics. **Since:** 26.0.1 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
| heartRateZone | Heart rate zone statistics. **Since:** 26.0.1 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
| step | Step count statistics. | [StepSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#stepsummary) | No |
| cadence | Cadence statistics. | [CadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadencesummary) | No |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
| location | Location statistics. | [LocationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#locationsummary) | No |
| runningForm | Running form statistics. | [RunningFormSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#runningformsummary) | No |
| runningFeature | Running feature. | [RunningFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#runningfeature) | No |
| analogPower | Virtual power statistics. **Since:** 26.0.1 | [AnalogPowerSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#analogpowersummary) | No |
| runPaceZone | Pace zone statistics. **Since:** 26.0.1 | [RunPaceZoneSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#runpacezonesummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.running.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-21)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
| cadence | Cadence details. | [Cadence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadence)[] | No |
| runningForm | Running form details. | [RunningForm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#runningform)[] | No |
| location | Location details. | [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#location)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |
