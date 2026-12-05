---
title: "Tennis"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-tennis
fileName: health-litewearable-tennis
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Tennis

This type of data is open starting from API version 6.1.1(24).

The following table lists the types of tennis records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.tennis.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-2) | Tennis. | Lite wearables (sports watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.tennis.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-1)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| startTime | Workout start time, which is a Unix timestamp in milliseconds. | number | Yes |
| totalTime | Total workout duration, in seconds. | number | Yes |
| targetDuration | Target workout duration, in seconds. The default value is **0**. | number | No |
| avgHeartRate | Average heart rate during the entire workout, in bpm. The default value is **0**. | number | No |
| maxHeartRate | Maximum heart rate during the workout, in bpm. The default value is **0**. | number | No |
| mHeartrateZoneType | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. | number | No |
| startHeartRate | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. | number | No |
| endHeartRate | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. | number | No |
| loadPeakLevel | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. | number | No |
| aerobicTrainingStress | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. | number | No |
| anaerobicTrainingStress | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. | number | No |
| recoveryTime | Estimated recovery time, in hours. The default value is **0**. | number | No |
| totalCalories | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). | number | Yes |
| activeCalorie | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). | number | Yes |
| forehand | Total number of forehand shots. The default value is **0**. | number | No |
| forehandTopspin | Number of forehand topspin shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| forehandFlat | Number of forehand flat shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| forehandBackspin | Number of forehand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| forehandVolley | Number of forehand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| forehandSmash | Number of forehand smashes. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| backhand | Total number of backhand shots. The default value is **0**. | number | No |
| backhandTopspin | Number of backhand topspin shots. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| backhandBackspin | Number of backhand slices. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| backhandVolley | Number of backhand volleys. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| backhandSmash | Number of backhand smashes. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| swingTimes | Total number of swings (including all forehand serves, forehand shots, and backhand shots). | number | Yes |
| maxContinuousRally | Longest rally. | number | Yes |
| serve | Number of serves. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| avgShotSpeed | Average swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 | number | No |
| maxShotSpeed | Maximum swing speed. Unit: km/h. Value range: [0, 500]. The default value is **0**. **Since:** 26.0.1 | number | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.tennis.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-1)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
