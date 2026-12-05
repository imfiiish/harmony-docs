---
title: "Skiing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-skiing
fileName: health-litewearable-skiing
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Skiing

This type of data is open starting from API version 26.0.1.

The following table lists the types of skiing records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.outdoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-7) | Outdoor snowboarding. | Lite wearables (sports watches) |
| [exerciseSequenceHelper.outdoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-8) | Outdoor alpine skiing. | Lite wearables (sports watches) |
| [exerciseSequenceHelper.indoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-9) | Indoor snowboarding. | Lite wearables (sports watches) |
| [exerciseSequenceHelper.indoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-10) | Indoor alpine skiing. | Lite wearables (sports watches) |
| [exerciseSequenceHelper.crossCountrySkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-11) | Cross-country skiing. | Lite wearables (sports watches) |
| [exerciseSequenceHelper.skiMountaineering.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-12) | Ski mountaineering. | Lite wearables (sports watches) |

#### Associated Statistical Data

- Field definition for outdoor snowboarding: [exerciseSequenceHelper.outdoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-6)
- Field definition for outdoor alpine skiing: [exerciseSequenceHelper.outdoorSkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-7)
  | **Field** | Description | **Type** | Mandatory |
  | --- | --- | --- | --- |
  | skiDuration | Skiing duration statistics. | [SkiDurationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skidurationsummary) | Yes |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | Yes |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | Yes |
  | tripTimes | Ski run statistics. | [SkiTripTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitriptimesummary) | Yes |
  | incline | Ski slope statistics. | [InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary) | Yes |
  | turns | Turn statistics. | [TurnsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#turnssummary) | Yes |
  | gForce | G-Force statistics. | [GForceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#gforcesummary) | Yes |
  | altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | Yes |
  | skiPisteRegion | Ski trail region statistics. | [SkiPisteRegionSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skipisteregionsummary) | Yes |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | Yes |
  | runwayRatio | Ski trail statistics. | [RunwayRatioSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#runwayratiosummary) | Yes |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | Yes |
- Field definition for indoor snowboarding: [exerciseSequenceHelper.indoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-8)
- Field definition for indoor alpine skiing: [exerciseSequenceHelper.indoorSkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-9)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | skiDuration | Skiing duration statistics. | [SkiDurationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skidurationsummary) | Yes |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | Yes |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | Yes |
  | tripTimes | Ski run statistics. | [SkiTripTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitriptimesummary) | Yes |
  | incline | Ski slope statistics. | Omit<[InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary), 'avgSlopeDegree' \|'avgUphillSlope' \| 'avgDownhillSlope'> | Yes |
  | turns | Turn statistics. | Omit<[TurnsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#turnssummary), 'totalTurnNumber'> | Yes |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | Yes |
- Field definition for cross-country skiing: [exerciseSequenceHelper.crossCountrySkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-10)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | Field | Description | Type | Mandatory |
  | -------- | -------- | -------- | -------- |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | Yes |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | Yes |
  | altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | Yes |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | Yes |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | Yes |
- Field definition for ski mountaineering: [exerciseSequenceHelper.skiMountaineering.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-11)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | Yes |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | Yes |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | Yes |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | Yes |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | Yes |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | Yes |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | Yes |
  | incline | Ski slope statistics. | Omit<[InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary), maxSlopeDegree \| avgSlopeDegree> | Yes |
  | altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | Yes |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | Yes |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | Yes |

#### Associated Detailed Data

- Field definition for outdoor snowboarding: [exerciseSequenceHelper.outdoorSnowboard.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-6)
- Field definition for outdoor alpine skiing: [exerciseSequenceHelper.outdoorSkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-7)
- Field definition for indoor snowboarding: [exerciseSequenceHelper.indoorSnowboard.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-8)
- Field definition for indoor alpine skiing: [exerciseSequenceHelper.indoorSkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-9)
- Field definition for cross-country skiing: [exerciseSequenceHelper.crossCountrySkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-10)
- Field definition for ski mountaineering: [exerciseSequenceHelper.skiMountaineering.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-11)
  | **Field** | Description | **Type** | Mandatory |
  | --- | --- | --- | --- |
  | exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
