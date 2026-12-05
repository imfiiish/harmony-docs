---
title: "Outdoor Cycling"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-cycling
fileName: health-wearable-cycling
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Outdoor Cycling

This type of data is open starting from API version 5.1.1(19).

The following table lists the types of outdoor cycling records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.cycling.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-7) | Outdoor cycling. | Wearables (smart watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.cycling.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-6)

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
| resistance | Resistance statistics. | [ResistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#resistancesummary) | No |
| pedalingCadence | Pedaling cadence statistics. | [PedalingCadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#pedalingcadencesummary) | No |
| power | Power statistics. | [PowerSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#powersummary) | No |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
| location | Location statistics. | [LocationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#locationsummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.cycling.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-6)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
| pedalingCadence | Pedaling cadence details. | [PedalingCadence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#pedalingcadence)[] | No |
| power | Power details. | [Power](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#power)[] | No |
| location | Location details. | [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#location)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |
| resistance | Resistance details. | [Resistance](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#resistance)[] | No |
