---
title: "healthFields (Health and Fitness Data Fields) (Lite)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite
fileName: health-api-healthfields-lite
lang: en
section: "Guides and API references > API references > Application Services > Health Service Kit > ArkTS APIs > Health and Fitness Data Type Constants and Model Definitions"
updated: "2026-12-02 11:55:16"
---
# healthFields (Health and Fitness Data Fields) (Lite)

This module provides a list of health and fitness data fields.

**Since:** 6.1.1(24)

#### Modules to Import

```
import healthStore from '@hms.health.store';
```

This module is a sub-module of **healthStore** and needs to be used in **healthStore.healthFields** mode.

#### Altitude

List of data fields about altitude details, which inherits from [healthStore.SequencePoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#sequencepoint).

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| altitude | number | No | No | Altitude. Unit: m |

#### ExerciseHeartRate

List of data fields about workout heart rate details, which inherits from [healthStore.SequencePoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#sequencepoint).

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| bpm | number | No | No | Workout heart rate details. Unit: beats/minute Value range: (0, 255) |

#### Speed

List of data fields about speed details, which inherits from [healthStore.SequencePoint](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#sequencepoint).

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Read-Only | Optional | **Description** |
| --- | --- | --- | --- | --- |
| speed | number | No | No | Speed details. Unit: m/s Value range: [0, ∞) |

#### QuantitySummary

List of statistical data fields in the base class.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| avg | number | Yes | Average value. Value range: [0, ∞). |
| max | number | Yes | Maximum value. Value range: [0, ∞). |
| min | number | No | Minimum value. Default value: **0**. Value range: [0, ∞). |

#### ExerciseHeartRateSummary

type ExerciseHeartRateSummary = QuantitySummary

List of data fields about workout heart rate statistics, which inherits from the **QuantitySummary** basic type.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [QuantitySummary](#quantitysummary) | List of statistical data fields in the base class. |

#### HeartRateZonesSummary

List of data fields about heart rate zone statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| heartRateZones | number | Yes | Heart rate zone statistics. Value range: [0, 2]. The value **0** indicates the maximum heart rate zone, **1** indicates the heart rate reserve zone, and **2** indicates the lactate threshold heart rate zone. |

#### SkiDurationSummary

List of data fields about skiing duration statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| skiDuration | number | Yes | Skiing duration, in seconds. |

#### TrainingLoadSummary

List of training load data fields.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| trainingLoad | number | Yes | Sum of aerobic training load and anaerobic training load. |
| aerobic | number | Yes | Aerobic training load. |
| anaerobic | number | Yes | Anaerobic training load. |

#### TrainingStressSummary

List of data fields about training stress statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| aerobic | number | Yes | Aerobic training stress. |
| anaerobic | number | Yes | Anaerobic training stress. |

#### CalorieSummary

List of data fields about calorie statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalories | number | No | Active calories burned during the workout. Unit: cal. Value range: (0, ∞). |

#### DistanceSummary

List of data fields about distance statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| totalDistance | number | Yes | Total distance, in meters. Value range: (0, ∞). |

#### AltitudeSummary

List of data fields about altitude statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| max | number | Yes | Maximum altitude, in meters. |
| min | number | Yes | Minimum altitude, in meters. |
| avg | number | No | Average altitude, in meters. |
| totalAscent | number | No | Total ascent, in meters. Value range: [0, ∞). |
| totalDescent | number | No | Total descent, in meters. Value range: [0, ∞). |

#### SkiSpeedSummary

type SkiSpeedSummary = Omit<QuantitySummary, 'min'>

List of data fields about skiing speed statistics, which inherits from the fields except **min** in the list of statistical data fields in the base class.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| Omit<[QuantitySummary](#quantitysummary), 'min'> | Fields except **min** in the list of statistical data fields in the base class. |

#### SpeedSummary

type SpeedSummary = QuantitySummary

List of data fields about speed statistics, which inherits from the **QuantitySummary** basic type.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [QuantitySummary](#quantitysummary) | List of statistical data fields in the base class. |

#### CadenceSummary

type CadenceSummary = QuantitySummary

List of data fields about cadence statistics, which inherits from the **QuantitySummary** basic type.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [QuantitySummary](#quantitysummary) | List of statistical data fields in the base class. |

#### AnalogPowerSummary

type AnalogPowerSummary = Omit<QuantitySummary, 'max'>

List of data fields about analog power statistics, which inherits from the fields except **min** in the list of statistical data fields in the base class.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| Omit<[QuantitySummary](#quantitysummary), 'max'> | Fields except **max** in the list of statistical data fields in the base class. |

#### RunPaceZoneSummary

List of data fields about pace zone statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| runPaceZoneConfig | string | Yes | Pace zone value. |
| runPaceZoneStatistics | string | Yes | Pace zone statistics duration. |

#### RunningFormSummary

List of data fields about running form statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| avgGroundContactTime | number | Yes | Average ground contact time, in ms. Value range: [0, 5000]. |
| avgVerticalOscillation | number | No | Average vertical oscillation, in cm. Default value: **0**. |
| avgGcTimeBalance | number | No | Average ground contact balance, in %. (The returned value is the ground contact balance of the left foot. The value of the right foot needs to be calculated separately. The sum of the two values is 100%.) Default value: **0**. |

#### StepSummary

List of data fields about step statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| totalSteps | number | Yes | Total number of steps. |

#### TurnsSummary

List of data fields about turn statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| totalTurnNumber | number | Yes | Total number of turns. Value range: [0, 9999]. |
| longRadiusTurn | number | Yes | Number of medium and long turns. Value range: [0, 9999]. |
| shortRadiusTurn | number | Yes | Number of short turns. Value range: [0, 9999]. |
| turnFrequency | number | No | Average turning frequency, in times/minute. Value range: [0, 200]. |
| leftTurnCount | number | No | Number of left turns. Value range: [0, 9999]. |
| rightTurnCount | number | No | Number of right turns. Value range: [0, 9999]. |

#### TemperatureSummary

List of data fields about temperature statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| temperature | number | Yes | Temperature, in °C. |

#### SkiPisteRegionSummary

List of data fields about ski trail region statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| skiPisteRegion | number | Yes | Region to which the ski trail belongs. Value range: [0, 3]. The value **0** indicates invalid, **1** indicates Europe, **2** indicates Japan, and **3** indicates North America. |

#### RunwayRatioSummary

List of data fields about ski trail ratio statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| novice | number | Yes | Novice ratio. Value range: [1, 100]. |
| beginner | number | Yes | Beginner ratio. Value range: [1, 100]. |
| intermediate | number | Yes | Intermediate trail ratio. Value range: [1, 100]. |
| advanced | number | Yes | Advanced trail ratio. Value range: [1, 100]. |

#### SkiTechStatsSummary

List of data fields about skiing technique statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| falls | number | Yes | Number of falls. Value range: [0, 9999]. |
| skidding | number | Yes | Number of skidded turns. Value range: [0, 100]. |
| skiddingRatio | number | Yes | Percentage of skidded turns. Value range: [0, 100]. |
| steering | number | Yes | Number of steered turns. Value range: [0, 9999]. |
| steeringRatio | number | Yes | Percentage of steered turns. Value range: [0, 100]. |
| carving | number | Yes | Number of carved turns. Value range: [0, 9999]. |
| carvingRatio | number | Yes | Percentage of carved turns. Value range: [0, 100]. |
| turnRoundness | number | Yes | Turn roundness. Value range: [0, 100]. |
| turnSymmetry | number | Yes | Turn symmetry. Value range: [0, 100]. |
| averageParallelism | number | Yes | Average parallelism. Value range: [0, 100]. |
| averageEdgingSync | number | Yes | Average edging sync. Value range: [0, 100]. |
| averageEdgeAngle | number | Yes | Average edging angle. Unit: degree. Value range: [0, 90]. |
| maxEdgeAngle | number | Yes | Maximum edging angle. Unit: degree. Value range: [0, 90]. |
| earlyMovementIndex | number | Yes | Early movement index. Value range: [0, 100]. |
| earlyWeightTransfer | number | Yes | Early weight transfer. Value range: [0, 100]. |
| earlyEdging | number | Yes | Proportion of the time for starting the early edging action in the entire turning period. Value range: [0, 100]. |
| progressiveEdging | number | Yes | Progressive edging. Unit: °/s. Value range: [0, 100]. |
| outsideSkiPressureIndex | number | Yes | Outer edge pressure index. Unit: kg. Value range: [0, 100]. |
| pressureSmoothnessIndex | number | Yes | Pressure smoothness index. Value range: [0, 100]. |

#### InclineSummary

List of data fields about slope statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| maxSlopePercent | number | Yes | Maximum slope percentage. Unit: %. |
| minSlopePercent | number | No | Minimum slope percentage. Unit: %. |
| maxSlopeDegree | number | Yes | Maximum slope degree. Unit: °. |
| avgSlopeDegree | number | Yes | Average slope degree. Unit: °. |
| avgUphillSlope | number | Yes | Average uphill slope. Unit: %. |
| avgDownhillSlope | number | Yes | Average downhill slope. Unit: %. |

#### GForceSummary

type GForceSummary = Omit<QuantitySummary, 'min'>

List of data fields about G-force statistics, which inherits from the fields except **min** in the list of statistical data fields in the base class.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| Omit<[QuantitySummary](#quantitysummary), 'min'> | Fields except **min** in the list of statistical data fields in the base class. |

#### SkiTripTimeSummary

List of data fields about skiing trip statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| tripTimes | number | Yes | Total number of skiing trips. |

#### SwingSpeedSummary

type SwingSpeedSummary = Omit<QuantitySummary, 'min'>

List of data fields about swing speed statistics, which inherits from the fields except **min** in the list of statistical data fields in the base class.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| Omit<[QuantitySummary](#quantitysummary), 'min'> | Fields except **min** in the list of statistical data fields in the base class. |

#### ServeSummary

List of data fields about serve statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| serve | number | Yes | Number of serves. Value range: [0, 10000]. |

#### PadelFeature

List of data fields about padel feature statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| bandeja | number | Yes | Number of bandejas. Value range: [0, 10000]. |
| vibora | number | Yes | Number of viboras. Value range: [0, 10000]. |
| forehandShot | number | Yes | Number of forehand shots. Value range: [0, 10000]. |
| forehandSmash | number | Yes | Number of forehand smashes. Value range: [0, 10000]. |
| forehandDrop | number | Yes | Number of forehand drops. Value range: [0, 10000]. |
| forehandBajada | number | Yes | Number of forehand bajadas. Value range: [0, 10000]. |
| forehandDrive | number | Yes | Number of forehand drives. Value range: [0, 10000]. |
| forehandBackspin | number | Yes | Number of forehand backspin shots. Value range: [0, 10000]. |
| forehandVolley | number | Yes | Number of forehand volleys. Value range: [0, 10000]. |
| backhandShot | number | Yes | Number of backhand shots. Value range: [0, 10000]. |
| backhandSmash | number | Yes | Number of backhand smashes. Value range: [0, 10000]. |
| backhandBajada | number | Yes | Number of backhand bajadas. Value range: [0, 10000]. |
| backhandDrop | number | Yes | Number of backhand drops. Value range: [0, 10000]. |
| backhandDrive | number | Yes | Number of backhand drives. Value range: [0, 10000]. |
| backhandBackspin | number | Yes | Number of backhand backspin shots. Value range: [0, 10000]. |
| backhandVolley | number | Yes | Number of backhand volleys. Value range: [0, 10000]. |

#### RecoveryTimeSummary

List of data fields about recovery time statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| recoveryTime | number | Yes | Recovery time. Unit: minute. |

#### TechStatsSummary

List of data fields about technical statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| swingTimes | number | Yes | Number of swings. Value range: [0, 20000]. |
| maxContinuousRally | number | Yes | Maximum number of continuous rallies. Value range: [0, 10000]. |
| movementDistance | number | Yes | Movement distance, in meters. Value range: [0, 99999]. |

#### ScoreStatsSummary

List of data fields about score statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| setsWon | number | Yes | Number of sets won. Value range: [0, 256]. |
| totalSets | number | Yes | Total number of sets. Value range: [0, 256]. |

#### GroupSummary

List of data fields about strength training group details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| trainingWeight | number[] | Yes | Training weight. The maximum length of the array is 10. |
| groupCount | number[] | Yes | Number of training groups. The maximum array length is 10. |
| groupTime | number[] | Yes | Training duration of each group. The maximum length of the array is 10. |

#### ActionSummary

List of data fields about strength training action details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| actionName | string | Yes | Action name. The value can contain a maximum of 50 bytes. |
| groupRestingTime | number | Yes | Rest time between groups. |
| actionTimes | number | No | Number of current training action groups. The default value is **0**. The value range is [0, 10]. |
| trainingVolume | number | No | Total training weight. The default value is **0**. |
| weightUnit | 'kg' \| 'lbs' | No | Training weight unit. The default value is **kg**. |
| groups | [GroupSummary](#groupsummary)[] | Yes | Details about the number of training groups. |

#### BadmintonDetail

List of data fields about badminton details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### BadmintonSummary

List of data fields about badminton statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| avgShotSpeed | number | No | Average shot speed, in km/h. The value range is [0, 500]. The default value is **0**. |
| maxShotSpeed | number | No | Maximum shot speed, in km/h. The value range is [0, 500]. The default value is **0**. |
| shots | number | No | Total number of shots. The value range is [0, 20000]. The default value is **0**. |
| maxContinuousRally | number | No | Maximum number of consecutive rallies. The value range is [0, 10000]. The default value is **0**. |
| forehandStroke | number | No | Number of forehand shots. The value range is [0, 10000]. The default value is **0**. |
| backhandStroke | number | No | Number of backhand shots. The value range is [0, 10000]. The default value is **0**. |
| overhandStroke | number | No | Number of overhead shots, such as serves and smashes. The value range is [0, 10000]. The default value is **0**. |
| underhandStroke | number | No | Number of underhand shots, such as lifts and drops. The value range is [0, 10000]. The default value is **0**. |
| smash | number | No | Number of smashes. The value range is [0, 10000]. The default value is **0**. |
| highClear | number | No | Number of clears. The value range is [0, 10000]. The default value is **0**. |

#### SoccerDetail

List of data fields about soccer details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### SoccerSummary

List of data fields about soccer statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| goalsTimes | number | No | Number of goals. The value range is [0, 10000]. The default value is **0**. |
| assistsTimes | number | No | Number of assists. The value range is [0, 10000]. The default value is **0**. |
| savesTimes | number | No | Number of saves. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| jumpTimes | number | No | Number of jumps. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| sprintTimes | number | No | Number of sprints. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| turnSpeedUpTimes | number | No | Number of turn accelerations. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| swerveSpeedUpTimes | number | No | Number of direction-change accelerations. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| playerPosition | number | No | Player position. Value range: [0, 100]. The default value is **0**. **0**: left forward; **1**: right forward; **2**: center forward; **3**: defender; **4**: attacking midfielder; **5**: goalkeeper; **6**: ball boy; **7**: midfielder; **8**: center-back; **9**: defensive midfielder; **10**: left-back; **11**: left defender; **12**: left midfielder; **13**: left winger; **14**: photographer; **15**: referee; **16**: right-back; **17**: right defender; **18**: right midfielder; **19**: right winger; **20**: shadow striker; **21**: substitute; **22**: sweeper. **Since:** 26.0.1 |
| maxJumpHeight | number | No | Maximum jump height, in cm. The default value is **0**. **Since:** 26.0.1 |
| maxAcceleration | number | No | Maximum acceleration. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| goalConceded | number | No | Number of conceded goals. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |

#### StrengthTrainingSummary

List of data fields about strength training statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| actionCount | number | No | Number of actions. The default value is **0**. |
| totalTrainingVolume | number | No | Total training capacity, in kg. The default value is **0**. |
| actionGroups | number | No | Total number of groups. The default value is **0**. |
| rpe | number | No | RPE. A larger value indicates a higher fatigue level. The value range is [1, 10]. The default value is **0**. |
| actions | [healthFields.ActionSummary](#actionsummary)[] | No | Number of action type groups. This field is empty by default. |

#### StrengthTrainingDetail

List of data fields about strength training record details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| heartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### TennisSummary

List of data fields about tennis statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| forehand | number | No | Total number of forehand shots. The default value is **0**. |
| forehandTopspin | number | No | Number of forehand topspin shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandFlat | number | No | Number of forehand flat shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandBackspin | number | No | Number of forehand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandVolley | number | No | Number of forehand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandSmash | number | No | Number of forehand smashes. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhand | number | No | Total number of backhand shots. The default value is **0**. |
| backhandTopspin | number | No | Number of backhand topspin shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandBackspin | number | No | Number of backhand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandVolley | number | No | Number of backhand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandSmash | number | No | Number of backhand smashes. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| swingTimes | number | Yes | Total number of swings (including all forehand serves, forehand shots, and backhand shots). |
| maxContinuousRally | number | Yes | Maximum number of consecutive shots. |
| serve | number | No | Number of serves. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| avgShotSpeed | number | No | Average swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 |
| maxShotSpeed | number | No | Maximum swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 |

#### TennisDetail

List of data fields about tennis details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### StairClimbSummary

List of data fields about stair climbing statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| totalSteps | number | Yes | Total step count. |
| elevationGain | number | Yes | Total elevation gain. |
| floors | number | No | Number of floors climbed. The default value is **0**. |
| avgFloorSpeed | number | No | Average number of floors per minute. |
| stairs | number | No | Number of stairs. Value range: [0, 79999]. The default value is **0**. **Since:** 26.0.1 |

#### StairClimbDetail

List of data fields about stair climbing details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### PickleBallSummary

List of data fields about pickleball statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| startTime | number | Yes | Workout start time, which is a Unix timestamp in milliseconds. |
| totalTime | number | Yes | Total workout duration, in seconds. |
| targetDuration | number | No | Target workout duration, in seconds. The default value is **0**. |
| avgHeartRate | number | No | Average heart rate during the entire workout, in bpm. The default value is **0**. |
| maxHeartRate | number | No | Maximum heart rate during the workout, in bpm. The default value is **0**. |
| mHeartrateZoneType | number | No | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. |
| startHeartRate | number | No | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. |
| endHeartRate | number | No | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. |
| loadPeakLevel | number | No | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. |
| aerobicTrainingStress | number | No | Aerobic training stress, which quantifies the aerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | No | Anaerobic training stress, which quantifies the anaerobic exercise load. The value range is [0.0, 5.0]. The default value is **0**. |
| recoveryTime | number | No | Estimated recovery time, in hours. The default value is **0**. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolism and activity consumption. Unit: cal. Value range: (0, ∞). |
| activeCalorie | number | Yes | Active calories burned during the workout (excluding basal metabolism). Unit: cal. Value range: (0, ∞). |
| forehand | number | No | Total number of forehand shots. The default value is **0**. |
| forehandDink | number | No | Number of forehand dinks. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandBackspin | number | No | Number of forehand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandVolley | number | No | Number of forehand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| forehandDrive | number | No | Number of forehand drives. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhand | number | No | Total number of backhand shots. The default value is **0**. |
| backhandDink | number | No | Number of backhand dinks. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandBackspin | number | No | Number of backhand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandVolley | number | No | Number of backhand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| backhandDrive | number | No | Number of backhand drives. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 |
| swingTimes | number | No | Total number of swings (including all forehand serves, forehand shots, and backhand shots). The default value is **0**. |
| swingSpeed | number | No | Swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 |
| maxContinuousRally | number | No | Maximum number of consecutive shots. The default value is **0**. |
| avgShotSpeed | number | No | Average swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 |
| maxShotSpeed | number | No | Maximum swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 |

#### PickleBallDetail

List of data fields about pickleball details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 6.1.1(24)

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### OutdoorSnowboardSummary

List of data fields about outdoor snowboarding statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| skiDuration | [SkiDurationSummary](#skidurationsummary) | Yes | Skiing duration statistics. |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |
| speed | [SkiSpeedSummary](#skispeedsummary) | Yes | Skiing speed statistics. |
| tripTimes | [SkiTripTimeSummary](#skitriptimesummary) | Yes | Number of skiing trips. |
| incline | Omit<[InclineSummary](#inclinesummary), 'avgSlopeDegree' \|'avgUphillSlope' \| 'avgDownhillSlope'> | Yes | Skiing slope statistics. |
| turns | Omit<[TurnsSummary](#turnssummary), 'totalTurnNumber'> | Yes | Turn statistics. |
| gForce | [GForceSummary](#gforcesummary) | Yes | G-Force statistics. |
| altitude | Omit<[AltitudeSummary](#altitudesummary), 'totalAscent'>; | Yes | Altitude statistics. |
| skiPisteRegion | [SkiPisteRegionSummary](#skipisteregionsummary) | Yes | Ski trail region statistics. |
| temperature | [TemperatureSummary](#temperaturesummary) | Yes | Temperature statistics. |
| runwayRatio | [RunwayRatioSummary](#runwayratiosummary) | Yes | Ski trail statistics. |
| skiTechStats | [SkiTechStatsSummary](#skitechstatssummary) | Yes | Skiing technique statistics. |

#### OutdoorSnowboardDetail

List of data fields about outdoor snowboarding details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### OutdoorSkiingSummary

type OutdoorSkiingSummary = OutdoorSnowboardSummary

List of data fields about outdoor skiing statistics, which inherits from outdoor snowboarding.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [OutdoorSnowboardSummary](#outdoorsnowboardsummary) | Data fields about outdoor snowboarding statistics. |

#### OutdoorSkiingDetail

type OutdoorSkiingDetail = OutdoorSnowboardDetail

List of data fields about outdoor skiing details, which inherits from outdoor snowboarding.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [OutdoorSnowboardDetail](#outdoorsnowboarddetail) | List of data fields about outdoor snowboarding details. |

#### IndoorSnowboardSummary

List of data fields about indoor snowboarding statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| skiDuration | [SkiDurationSummary](#skidurationsummary) | Yes | Skiing duration statistics. |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |
| speed | [SkiSpeedSummary](#skispeedsummary) | Yes | Skiing speed statistics. |
| tripTimes | [SkiTripTimeSummary](#skitriptimesummary) | Yes | Number of skiing trips. |
| incline | Omit<[InclineSummary](#inclinesummary), 'avgSlopeDegree' \|'avgUphillSlope' \| 'avgDownhillSlope'> | Yes | Skiing slope statistics. |
| turns | Omit<[TurnsSummary](#turnssummary), 'totalTurnNumber'> | Yes | Turn statistics. |
| skiTechStats | [SkiTechStatsSummary](#skitechstatssummary) | Yes | Skiing technique statistics. |

#### IndoorSnowboardDetail

List of data fields about indoor snowboarding details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### IndoorSkiingSummary

type IndoorSkiingSummary = IndoorSnowboardSummary

List of data fields about indoor skiing statistics, which inherits from indoor snowboarding.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [IndoorSnowboardSummary](#indoorsnowboardsummary) | List of data fields about indoor snowboarding statistics. |

#### IndoorSkiingDetail

type IndoorSkiingDetail = IndoorSnowboardDetail

List of data fields about indoor skiing details, which inherits from indoor snowboarding.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Type** | **Description** |
| --- | --- |
| [IndoorSnowboardDetail](#indoorsnowboarddetail) | List of data fields about indoor snowboarding details. |

#### CrossCountrySkiingSummary

List of data fields about cross-country skiing statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |
| speed | [SkiSpeedSummary](#skispeedsummary) | Yes | Skiing speed statistics. |
| altitude | [AltitudeSummary](#altitudesummary) | Yes | Altitude statistics. |
| temperature | [TemperatureSummary](#temperaturesummary) | Yes | Temperature statistics. |
| skiTechStats | [SkiTechStatsSummary](#skitechstatssummary) | Yes | Skiing technique statistics. |

#### CrossCountrySkiingDetail

List of data fields about cross-country skiing details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### SkiMountaineeringSummary

List of data fields about ski mountaineering statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |
| speed | [SkiSpeedSummary](#skispeedsummary) | Yes | Skiing speed statistics. |
| incline | Omit<[InclineSummary](#inclinesummary), maxSlopeDegree \|avgSlopeDegree> | Yes | Skiing slope statistics. |
| altitude | [AltitudeSummary](#altitudesummary) | Yes | Altitude statistics. |
| temperature | [TemperatureSummary](#temperaturesummary) | Yes | Temperature statistics. |
| skiTechStats | [SkiTechStatsSummary](#skitechstatssummary) | Yes | Skiing technique statistics. |

#### SkiMountaineeringDetail

List of data fields about ski mountaineering details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### PadelSummary

List of data fields about padel statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| serve | [ServeSummary](#servesummary) | Yes | Serve statistics. |
| swingSpeed | [SwingSpeedSummary](#swingspeedsummary) | Yes | Swing speed statistics. |
| padelFeature | [PadelFeature](#padelfeature) | Yes | Padel feature statistics. |
| techStats | [TechStatsSummary](#techstatssummary) | Yes | Technical data statistics. |
| scoreStats | [ScoreStatsSummary](#scorestatssummary) | Yes | Score statistics. |

#### PadelDetail

List of data fields about padel details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### PilatesSummary

List of data fields about Pilates statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |

#### PilatesDetail

List of data fields about Pilates details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### FreeTrainingSummary

List of data fields about free training statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |

#### FreeTrainingDetail

List of data fields about free training details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### RunningSummary

List of data fields about outdoor running statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| speed | [SpeedSummary](#speedsummary) | Yes | Speed statistics. |
| cadence | [CadenceSummary](#cadencesummary) | Yes | Cadence statistics. |
| step | [StepSummary](#stepsummary) | Yes | Step count statistics. |
| altitude | [AltitudeSummary](#altitudesummary) | Yes | Altitude statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |
| analogPower | [AnalogPowerSummary](#analogpowersummary) | No | Analog power statistics. |
| runningForm | [RunningFormSummary](#runningformsummary) | No | Running form statistics. |
| runPaceZone | [RunPaceZoneSummary](#runpacezonesummary) | No | Pace zone statistics. |

#### RunningDetail

List of data fields about outdoor running details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |

#### CyclingSummary

List of data fields about outdoor cycling statistics.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRateSummary](#exerciseheartratesummary) | No | Workout heart rate statistics. |
| heartRateZone | [HeartRateZonesSummary](#heartratezonessummary) | Yes | Heart rate zone statistics. |
| trainingLoad | [TrainingLoadSummary](#trainingloadsummary) | Yes | Training load statistics. |
| trainingStress | [TrainingStressSummary](#trainingstresssummary) | Yes | Training stress statistics. |
| recoveryTime | [RecoveryTimeSummary](#recoverytimesummary) | Yes | Recovery time statistics. |
| calorie | [CalorieSummary](#caloriesummary) | Yes | Calorie statistics. |
| speed | [SpeedSummary](#speedsummary) | Yes | Speed statistics. |
| altitude | [AltitudeSummary](#altitudesummary) | Yes | Altitude statistics. |
| distance | [DistanceSummary](#distancesummary) | Yes | Distance statistics. |

#### CyclingDetail

List of data fields about outdoor cycling details.

**System capability:** SystemCapability.Health.HealthStore.Lite

**Since:** 26.0.1

**Model restriction:** This API can be used only in the FA model.

| **Name** | **Type** | Mandatory | **Description** |
| --- | --- | --- | --- |
| exerciseHeartRate | [ExerciseHeartRate](#exerciseheartrate)[] | No | List of workout heart rate details. If this field is not set, it is empty by default. |
