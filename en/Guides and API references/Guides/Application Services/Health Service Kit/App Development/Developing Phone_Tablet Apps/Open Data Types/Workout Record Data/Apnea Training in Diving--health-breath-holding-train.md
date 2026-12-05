---
title: "Apnea Training in Diving"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-breath-holding-train
fileName: health-breath-holding-train
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Apnea Training in Diving

The following table lists the types of apnea training records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.breathHoldingTrain.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-6) | Apnea training in diving. | Selected professional watches and bands |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.breathHoldingTrain.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| breathHoldingTrainFeature | Diving apnea training feature. | [BreathHoldingTrainFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#breathholdingtrainfeature) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.breathHoldingTrain.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
