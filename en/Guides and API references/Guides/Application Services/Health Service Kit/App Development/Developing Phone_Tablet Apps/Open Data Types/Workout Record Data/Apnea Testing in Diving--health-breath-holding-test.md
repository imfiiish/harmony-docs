---
title: "Apnea Testing in Diving"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-breath-holding-test
fileName: health-breath-holding-test
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Apnea Testing in Diving

The following table lists the types of apnea testing records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.breathHoldingTest.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-5) | Apnea testing in diving. | Selected professional watches and bands |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.breathHoldingTest.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-4)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| breathHoldingTestFeature | Diving apnea test feature. | [BreathHoldingTestFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#breathholdingtestfeature) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.breathHoldingTest.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-4)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
