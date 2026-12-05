---
title: "Elliptical Machine"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-elliptical
fileName: health-elliptical
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Elliptical Machine

The following table lists the types of workout records on an elliptical machine.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.elliptical.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-9) | Elliptical machine. | Bands and watches |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.elliptical.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-8)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
| speed | Speed statistics. | [SpeedSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speedsummary) | No |
| step | Step count statistics. | [StepSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#stepsummary) | No |
| cadence | Cadence statistics. | [CadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadencesummary) | No |
| resistance | Resistance statistics. | [ResistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#resistancesummary) | No |
| pedalingCadence | Pedaling cadence statistics. | [PedalingCadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#pedalingcadencesummary) | No |
| power | Power statistics. | [PowerSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#powersummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.elliptical.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-8)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
| pedalingCadence | Pedaling cadence details. | [PedalingCadence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#pedalingcadence)[] | No |
| power | Power details. | [Power](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#power)[] | No |
| cadence | Cadence details. | [Cadence](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadence)[] | No |
