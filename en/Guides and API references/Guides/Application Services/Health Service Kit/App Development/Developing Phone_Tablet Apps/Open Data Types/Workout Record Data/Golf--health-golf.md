---
title: "Golf"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-golf
fileName: health-golf
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Golf

#### Golf (Driving Range Mode)

#### Types of Golf Records (Driving Range Mode)

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.golfPractice.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-11) | Golf (Driving Range mode). | Bands and watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.golfPractice.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| golfPracticeFeature | Golf (Driving Range mode) feature. | [GolfPracticeFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#golfpracticefeature) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.golfPractice.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-10)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |

#### Golf (Course Mode)

#### Types of Golf Records (Course Mode)

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.golfCourseModel.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-10) | Golf (Course mode). | Bands and watches |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.golfCourseModel.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-9)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| golfCourseModelFeature | Golf (Course mode) feature. | [GolfCourseModelFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#golfcoursemodelfeature) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| step | Step count statistics. | [StepSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#stepsummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | No |
| cadence | Cadence statistics. | [CadenceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#cadencesummary) | No |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.golfCourseModel.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-9)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |
