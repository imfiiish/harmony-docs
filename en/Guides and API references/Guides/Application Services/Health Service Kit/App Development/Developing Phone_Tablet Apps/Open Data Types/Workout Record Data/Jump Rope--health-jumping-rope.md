---
title: "Jump Rope"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-jumping-rope
fileName: health-jumping-rope
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Jump Rope

The following table lists the types of jump rope records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.jumpingRope.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-16) | Jump rope. | AI jump ropes and smart jump ropes |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.jumpingRope.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| jumpingRopeFeature | Jump rope feature. | [JumpingRopeFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#jumpingropefeature) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| skipSpeed | Speed statistics. | [SkipSpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skipspeedsummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.jumpingRope.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| skipSpeed | Speed details. | [SkipSpeed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skipspeed)[] | No |
