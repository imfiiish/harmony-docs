---
title: "exerciseSequenceHelper (锻炼记录类型常量)(Lite)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite
fileName: health-api-exercisesequencehelper-lite
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Health Service Kit（运动健康服务） > ArkTS API > 运动健康数据类型常量及模型定义"
updated: "2026-11-30 07:17:13"
---
# exerciseSequenceHelper (锻炼记录类型常量)(Lite)

本模块提供锻炼记录数据类型常量及数据模型。

**起始版本：** 6.1.1(24)

#### 导入模块

```
import healthStore from '@hms.health.store';
```

此模块为healthStore子模块，需通过healthStore.exerciseSequenceHelper方式使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| DATA_TYPE | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#datatype) | 锻炼记录数据类型。 |

#### badminton

羽毛球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 羽毛球子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.BadmintonSummary

羽毛球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BadmintonSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#badmintonsummary) | 羽毛球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.BadmintonDetail

羽毛球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BadmintonDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#badmintondetail) | 羽毛球详情数据字段列表。 |

#### tennis

网球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 网球子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.TennisSummary

网球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.TennisSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#tennissummary) | 网球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.TennisDetail

网球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.TennisDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#tennisdetail) | 网球详情数据字段列表。 |

#### stairClimb

爬楼数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 爬楼子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.StairClimbSummary

爬楼统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StairClimbSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#stairclimbsummary) | 爬楼统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.StairClimbDetail

爬楼详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StairClimbDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#stairclimbdetail) | 爬楼详情数据字段列表。 |

#### soccer

足球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 足球子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.SoccerSummary

足球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SoccerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#soccersummary) | 足球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SoccerDetail

足球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SoccerDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#soccerdetail) | 足球详情数据字段列表。 |

#### pickleBall

匹克球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 匹克球子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.PickleBallSummary

匹克球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PickleBallSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#pickleballsummary) | 匹克球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PickleBallDetail

匹克球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PickleBallDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#pickleballdetail) | 匹克球详情数据字段列表。 |

#### strengthTraining

力量训练数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 力量训练子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.StrengthTrainingSummary

力量训练统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StrengthTrainingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#strengthtrainingsummary) | 力量训练统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.StrengthTrainingDetail

力量训练详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StrengthTrainingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#strengthtrainingdetail) | 力量训练详情数据字段列表。 |

#### OutdoorSnowboard

户外单板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外单板滑雪子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.OutdoorSnowboardSummary

户外单板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSnowboardSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#outdoorsnowboardsummary) | 户外单板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.OutdoorSnowboardDetail

户外单板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSnowboardDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#outdoorsnowboarddetail) | 户外单板滑雪详情数据字段列表。 |

#### OutdoorSkiing

户外双板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外双板滑雪子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.OutdoorSkiingSummary

户外双板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#outdoorskiingsummary) | 户外双板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.OutdoorSkiingDetail

户外双板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#outdoorskiingdetail) | 户外双板滑雪详情数据字段列表。 |

#### IndoorSnowboard

室内单板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 室内单板滑雪子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.IndoorSnowboardSummary

室内单板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSnowboardSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#indoorsnowboardsummary) | 室内单板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.IndoorSnowboardDetail

室内单板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSnowboardDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#indoorsnowboarddetail) | 室内单板滑雪详情数据字段列表。 |

#### IndoorSkiing

室内双板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 室内双板滑雪子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.IndoorSkiingSummary

室内双板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#indoorskiingsummary) | 室内双板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.IndoorSkiingDetail

室内双板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#indoorskiingdetail) | 室内双板滑雪详情数据字段列表。 |

#### CrossCountrySkiing

越野滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 越野滑雪子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.CrossCountrySkiingSummary

越野滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CrossCountrySkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#crosscountryskiingsummary) | 越野滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CrossCountrySkiingDetail

越野滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CrossCountrySkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#crosscountryskiingdetail) | 越野滑雪详情数据字段列表。 |

#### SkiMountaineering

滑雪登山数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 滑雪登山子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.SkiMountaineeringSummary

滑雪登山统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiMountaineeringSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skimountaineeringsummary) | 滑雪登山统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SkiMountaineeringDetail

滑雪登山详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiMountaineeringDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skimountaineeringdetail) | 滑雪登山详情数据字段列表。 |

#### Padel

笼式网球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 笼式网球子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.PadelSummary

笼式网球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PadelSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#padelsummary) | 笼式网球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PadelDetail

笼式网球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PadelDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#padeldetail) | 笼式网球详情数据字段列表。 |

#### Running

户外跑步数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外跑步子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.RunningSummary

户外跑步统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#runningsummary) | 户外跑步统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RunningDetail

户外跑步详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#runningdetail) | 户外跑步详情数据字段列表。 |

#### Pilates

普拉提数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 普拉提子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.PilatesSummary

普拉提统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PilatesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#pilatessummary) | 普拉提统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PilatesDetail

普拉提详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PilatesDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#pilatesdetail) | 普拉提详情数据字段列表。 |

#### FreeTraining

自由训练数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 自由训练子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.FreeTrainingSummary

自由训练统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.FreeTrainingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#freetrainingsummary) | 自由训练统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.FreeTrainingDetail

自由训练详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.FreeTrainingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#freetrainingdetail) | 自由训练详情数据字段列表。 |

#### Cycling

户外骑行数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#subdatatype) | 户外骑行子数据类型。 |

#### SummaryFields

type SummaryFields = healthFields.CyclingSummary

户外骑行统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#cyclingsummary) | 户外骑行统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CyclingDetail

户外骑行详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在FA模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#cyclingdetail) | 户外骑行详情数据字段列表。 |
