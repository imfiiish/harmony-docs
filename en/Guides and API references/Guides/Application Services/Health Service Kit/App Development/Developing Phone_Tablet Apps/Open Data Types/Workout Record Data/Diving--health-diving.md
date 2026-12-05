---
title: "Diving"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-diving
fileName: health-diving
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Diving

#### Freediving

#### Types of Freediving Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.diving.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-8) | Freediving. | Selected professional watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.diving.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| divingFeature | Freediving feature. | [DivingFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#divingfeature) | Yes |
| location | Location statistics. | [LocationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#locationsummary) | No |
| divingDepth | Diving depth statistics. | [DivingDepthSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#divingdepthsummary) | No |
| waterTemperature | Water temperature statistics. | [WaterTemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#watertemperaturesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.diving.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| divingDepth | Diving depth details. | [DivingDepth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#divingdepth)[] | No |
| waterTemperature | Water temperature details. | [WaterTemperature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#watertemperature)[] | No |

#### Scuba Diving

#### Types of Scuba Diving Records

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.scubaDiving.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper#constant-23) | Scuba diving. | Selected professional watches |

#### Associated Statistical Data

- Field definition: exerciseSequenceHelper.scubaDiving.SummaryFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| scubaDivingFeature | Scuba diving feature. | [ScubaDivingFeature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#scubadivingfeature) | Yes |
| location | Location statistics. | [LocationSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#locationsummary) | No |
| divingDepth | Diving depth statistics. | [DivingDepthSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#divingdepthsummary) | No |
| waterTemperature | Water temperature statistics. | [WaterTemperatureSummary](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#watertemperaturesummary) | No |

#### Associated Detailed Data

- Field definition: exerciseSequenceHelper.scubaDiving.DetailFields

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| divingDepth | Diving depth details. | [DivingDepth](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#divingdepth)[] | No |
| waterTemperature | Water temperature details. | [WaterTemperature](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields#watertemperature)[] | No |
