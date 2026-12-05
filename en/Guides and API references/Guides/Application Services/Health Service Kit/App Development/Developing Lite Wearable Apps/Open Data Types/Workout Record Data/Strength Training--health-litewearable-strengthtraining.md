---
title: "Strength Training"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-strengthtraining
fileName: health-litewearable-strengthtraining
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Strength Training

This type of data is open starting from API version 6.1.1(24).

The following table lists the types of strength training records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.strengthTraining.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-6) | Strength training. | Lite wearables (sports watches) |

#### Associated Statistical Data

-Field definition: [exerciseSequenceHelper.strengthTraining.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-5)

| **Field** | Description | Type | Mandatory |
| --- | --- | --- | --- |
| **Field** | Description | **Type** | Mandatory |
| -------- | -------- | -------- | -------- |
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
| actionCount | Number of actions. The default value is **0**. | number | No |
| totalTrainingVolume | Total training volume, in kg. The default value is **0**. | number | No |
| actionGroups | Total number of groups. The default value is **0**. | number | No |
| rpe | RPE. A larger value indicates a higher fatigue level. The value range is [1, 10]. The default value is **0**. | number | No |
| actions | Number of action type groups. This field is empty by default. | [healthFields.ActionSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#actionsummary)[] | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.strengthTraining.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-5)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
