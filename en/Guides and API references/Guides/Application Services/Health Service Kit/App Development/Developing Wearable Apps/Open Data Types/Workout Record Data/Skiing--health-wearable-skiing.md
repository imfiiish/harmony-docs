---
title: "Skiing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-wearable-skiing
fileName: health-wearable-skiing
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Skiing

This type of data is open starting from API version 26.0.1.

The following table lists the types of skiing records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.outdoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-31) | Outdoor snowboarding. | Wearables (smart watches) |
| [exerciseSequenceHelper.outdoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-32) | Outdoor alpine skiing. | Wearables (smart watches) |
| [exerciseSequenceHelper.indoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-33) | Indoor snowboarding. | Wearables (smart watches) |
| [exerciseSequenceHelper.indoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-34) | Indoor alpine skiing. | Wearables (smart watches) |
| [exerciseSequenceHelper.crossCountrySkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-35) | Cross-country skiing. | Wearables (smart watches) |
| [exerciseSequenceHelper.skiMountaineering.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-36) | Ski mountaineering. | Wearables (smart watches) |

#### Associated Statistical Data

- Field definition for outdoor snowboarding: [exerciseSequenceHelper.outdoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-30)
- Field definition for outdoor alpine skiing: [exerciseSequenceHelper.outdoorSkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-31)
  | **Field** | Description | **Type** | Mandatory |
  | --- | --- | --- | --- |
  | skiDuration | Skiing duration statistics. | [SkiDurationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skidurationsummary) | No |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | No |
  | tripTimes | Number of runs. | [SkiTripTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitriptimesummary) | No |
  | incline | Skiing slope statistics. | Omit<[InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#inclinesummary), 'avgSlopeDegree' \|'avgUphillSlope' \| 'avgDownhillSlope'> | No |
  | turns | Turn statistics. | Omit<[TurnsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#turnssummary), 'totalTurnNumber'> | No |
  | gForce | G-force statistics. | [GForceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#gforcesummary) | No |
  | altitude | Altitude statistics. | Omit<[AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary), 'totalAscent'> | No |
  | skiPisteRegion | Ski trail region statistics. | [SkiPisteRegionSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skipisteregionsummary) | No |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | No |
  | runwayRatio | Ski trail statistics. | [RunwayRatioSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#runwayratiosummary) | No |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | No |
- Field definition for indoor snowboarding: [exerciseSequenceHelper.indoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-32)
- Field definition for indoor alpine skiing: [exerciseSequenceHelper.indoorSkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-33)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | skiDuration | Skiing duration statistics. | [SkiDurationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skidurationsummary) | No |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | No |
  | tripTimes | Number of runs. | [SkiTripTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitriptimesummary) | No |
  | incline | Skiing slope statistics. | Omit<[InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#inclinesummary), 'avgSlopeDegree' \| 'avgUphillSlope' \| 'avgDownhillSlope'> | No |
  | turns | Turn statistics. | Omit<[TurnsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#turnssummary), 'totalTurnNumber'> | No |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | No |
- Field definition for cross-country skiing: [exerciseSequenceHelper.crossCountrySkiing.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-34)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | No |
  | altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | No |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | No |
- Field definition for ski mountaineering: [exerciseSequenceHelper.skiMountaineering.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-35)
  | **Field** | Description | Type | Mandatory |
  | --- | --- | --- | --- |
  | exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
  | heartRateZone | Heart rate zone statistics. | [HeartRateZonesSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | No |
  | trainingLoad | Training load statistics. | [TrainingLoadSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | No |
  | trainingStress | Training stress statistics. | [TrainingStressSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | No |
  | recoveryTime | Recovery time statistics. | [RecoveryTimeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | No |
  | calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | No |
  | distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
  | speed | Skiing speed statistics. | [SkiSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | No |
  | incline | Skiing slope statistics. | Omit<[InclineSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#inclinesummary), 'maxSlopeDegree' \| 'avgSlopeDegree'> | No |
  | altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
  | temperature | Temperature statistics. | [TemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | No |
  | skiTechStats | Skiing technique statistics. | [SkiTechStatsSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | No |

#### Associated Detailed Data

- Field definition for outdoor snowboarding: [exerciseSequenceHelper.outdoorSnowboard.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-30)
- Field definition for outdoor alpine skiing: [exerciseSequenceHelper.outdoorSkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-31)
- Field definition for indoor snowboarding: [exerciseSequenceHelper.indoorSnowboard.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-32)
- Field definition for indoor alpine skiing: [exerciseSequenceHelper.indoorSkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-33)
- Field definition for cross-country skiing: [exerciseSequenceHelper.crossCountrySkiing.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-34)
- Field definition for ski mountaineering: [exerciseSequenceHelper.skiMountaineering.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-35)
  | **Field** | Description | **Type** | Mandatory |
  | --- | --- | --- | --- |
  | exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
