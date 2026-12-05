---
title: "Skiing"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-skiing
fileName: health-skiing
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Skiing

#### Biathlon

#### Types of Biathlon Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.biathlon.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-3) | Biathlon. | Bands and watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.biathlon.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.biathlon.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |

#### Skiing

#### Types of Skiing Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.skiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-24) | Skiing. | Bands and watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.skiing.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| skiingFeature | Skiing feature. | [SkiingFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#skiingfeature) | Yes |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.skiing.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
| location | Location details. | [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#location)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |

#### Snowboarding

#### Types of Snowboarding Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.snowboarding.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-26) | Snowboarding. | Bands and watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.snowboarding.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| distance | Distance statistics. | [DistanceSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#distancesummary) | Yes |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| snowboardingFeature | Snowboarding feature. | [SnowboardingFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#snowboardingfeature) | Yes |
| altitude | Altitude statistics. | [AltitudeSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | No |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.snowboarding.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
| location | Location details. | [Location](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#location)[] | No |
| altitude | Altitude details. | [Altitude](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#altitude)[] | No |

#### Sledding

#### Types of Sledding Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.sled.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-25) | Sledding. | Bands and watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.sled.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| calorie | Calorie statistics. | [CalorieSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | Yes |
| exerciseHeartRate | Workout heart rate statistics. | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.sled.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | No |
| speed | Speed details. | [Speed](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#speed)[] | No |
