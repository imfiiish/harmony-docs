---
title: "Basketball"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-basketball
fileName: health-basketball
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Basketball

The following table lists the types of basketball playing records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.basketball.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-2) | Basketball. | Smart bands supporting basketball workout tracking. |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.basketball.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| basketballFeature | Basketball features. | [BasketballFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#basketballfeature) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| jump | Jump statistics. | [JumpSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#jumpsummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.basketball.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| jump | Jump details. | [Jump](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#jump)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
