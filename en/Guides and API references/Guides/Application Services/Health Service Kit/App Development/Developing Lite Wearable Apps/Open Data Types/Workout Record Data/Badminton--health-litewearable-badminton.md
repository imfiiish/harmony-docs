---
title: "Badminton"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-badminton
fileName: health-litewearable-badminton
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Badminton

This type of data is open starting from API version 6.1.1(24).

The following table lists the types of badminton records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.badminton.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-1) | Badminton. | Lite wearables (sports watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.badminton.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields)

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
| avgShotSpeed | Average shot speed, in km/h. The value range is [0, 500]. The default value is **0**. | number | No |
| maxShotSpeed | Maximum shot speed, in km/h. The value range is [0, 500]. The default value is **0**. | number | No |
| shots | Total number of shots. The value range is [0, 20000]. The default value is **0**. | number | No |
| maxContinuousRally | Maximum number of consecutive rallies. The value range is [0, 10000]. The default value is **0**. | number | No |
| forehandStroke | Number of forehand shots. The value range is [0, 10000]. The default value is **0**. | number | No |
| backhandStroke | Number of backhand shots. The value range is [0, 10000]. The default value is **0**. | number | No |
| overhandStroke | Number of overhead shots, such as serves and smashes. The value range is [0, 10000]. The default value is **0**. | number | No |
| underhandStroke | Number of underhand shots, such as lifts and drops. The value range is [0, 10000]. The default value is **0**. | number | No |
| smash | Number of smashes. The value range is [0, 10000]. The default value is **0**. | number | No |
| highClear | Number of clears. The value range is [0, 10000]. The default value is **0**. | number | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.badminton.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
