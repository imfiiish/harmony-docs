---
title: "exerciseSequenceHelper (锻炼记录类型常量)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper
fileName: health-api-exercisesequencehelper
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Health Service Kit（运动健康服务） > ArkTS API > 运动健康数据类型常量及模型定义"
updated: "2026-11-30 07:17:13"
---
# exerciseSequenceHelper (锻炼记录类型常量)

本模块提供锻炼记录数据类型常量及数据模型。

**起始版本：** 5.0.0(12)

#### 导入模块

```
import { healthStore } from '@kit.HealthServiceKit';
```

此模块为healthStore子模块，需通过healthStore.exerciseSequenceHelper方式使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| DATA_TYPE | [healthStore.DataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#datatype) | 锻炼记录数据类型。 |

#### adventures

户外探险数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外探险子数据类型。 |

#### Model

type Model = healthModels.Adventures

户外探险锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Adventures](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#adventures) | 户外探险锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.AdventuresSummary

户外探险统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.AdventuresSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#adventuressummary) | 户外探险统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.AdventuresDetail

户外探险详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.AdventuresDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#adventuresdetail) | 户外探险详情数据字段列表。 |

#### basketball

篮球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 篮球子数据类型。 |

#### Model

type Model = healthModels.Basketball

篮球锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Basketball](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#basketball) | 篮球锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.BasketballSummary

篮球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BasketballSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#basketballsummary) | 篮球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.BasketballDetail

篮球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BasketballDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#basketballdetail) | 篮球详情数据字段列表。 |

#### biathlon

冬季两项数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 冬季两项子数据类型。 |

#### Model

type Model = healthModels.Biathlon

冬季两项锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Biathlon](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#biathlon) | 冬季两项锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.BiathlonSummary

冬季两项统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BiathlonSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#biathlonsummary) | 冬季两项统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.BiathlonDetail

冬季两项详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BiathlonDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#biathlondetail) | 冬季两项详情数据字段列表。 |

#### bmx

BMX自行车数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | BMX自行车子数据类型。 |

#### Model

type Model = healthModels.Bmx

BMX自行车锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Bmx](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#bmx) | BMX自行车锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.CyclingSummary

BMX自行车统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingsummary) | BMX自行车统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CyclingDetail

BMX自行车详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingdetail) | BMX自行车详情数据字段列表。 |

#### breathHoldingTest

闭气测试数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 闭气测试子数据类型。 |

#### Model

type Model = healthModels.BreathHoldingTest

闭气测试锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.BreathHoldingTest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#breathholdingtest) | 闭气测试锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.BreathHoldingTestSummary

闭气测试统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BreathHoldingTestSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#breathholdingtestsummary) | 闭气测试统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.BreathHoldingTestDetail

闭气测试详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BreathHoldingTestDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#breathholdingtestdetail) | 闭气测试详情数据字段列表。 |

#### breathHoldingTrain

闭气训练数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 闭气训练子数据类型。 |

#### Model

type Model = healthModels.BreathHoldingTrain

闭气训练锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.BreathHoldingTrain](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#breathholdingtrain) | 闭气训练锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.BreathHoldingTrainSummary

闭气训练统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BreathHoldingTrainSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#breathholdingtrainsummary) | 闭气训练统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.BreathHoldingTrainDetail

闭气训练详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.BreathHoldingTrainDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#breathholdingtraindetail) | 闭气训练详情数据字段列表。 |

#### cycling

户外骑行数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外骑行子数据类型。 |

#### Model

type Model = healthModels.Cycling

户外骑行锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Cycling](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#cycling) | 户外骑行锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.CyclingSummary

户外骑行统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingsummary) | 户外骑行统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CyclingDetail

户外骑行详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingdetail) | 户外骑行详情数据字段列表。 |

#### diving

自由潜水数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 自由潜水子数据类型。 |

#### Model

type Model = healthModels.Diving

自由潜水锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Diving](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#diving) | 自由潜水锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.DivingSummary

自由潜水统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.DivingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingsummary) | 自由潜水统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.DivingDetail

自由潜水详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.DivingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#divingdetail) | 自由潜水详情数据字段列表。 |

#### elliptical

椭圆机数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 椭圆机子数据类型。 |

#### Model

type Model = healthModels.Elliptical

椭圆机锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Elliptical](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#elliptical) | 椭圆机锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.EllipticalSummary

椭圆机统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.EllipticalSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#ellipticalsummary) | 椭圆机统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.EllipticalDetail

椭圆机详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.EllipticalDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#ellipticaldetail) | 椭圆机详情数据字段列表。 |

#### golfCourseModel

高尔夫场地模式数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 高尔夫场地模式子数据类型。 |

#### Model

type Model = healthModels.GolfCourseModel

高尔夫场地模式锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.GolfCourseModel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#golfcoursemodel) | 高尔夫场地模式锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.GolfCourseModelSummary

高尔夫场地模式统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.GolfCourseModelSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#golfcoursemodelsummary) | 高尔夫场地模式统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.GolfCourseModelDetail

高尔夫场地模式详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.GolfCourseModelDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#golfcoursemodeldetail) | 高尔夫场地模式详情数据字段列表。 |

#### golfPractice

高尔夫练习场模式数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 高尔夫练习场模式子数据类型。 |

#### Model

type Model = healthModels.GolfPractice

高尔夫练习场模式锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.GolfPractice](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#golfpractice) | 高尔夫练习场模式锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.GolfPracticeSummary

高尔夫练习场模式统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.GolfPracticeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#golfpracticesummary) | 高尔夫练习场模式统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.GolfPracticeDetail

高尔夫练习场模式详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.GolfPracticeDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#golfpracticedetail) | 高尔夫练习场模式详情数据字段列表。 |

#### hiking

徒步数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 徒步子数据类型。 |

#### Model

type Model = healthModels.Hiking

徒步锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Hiking](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#hiking) | 徒步锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.WalkingSummary

徒步统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingsummary) | 徒步统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.WalkingDetail

徒步详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingdetail) | 徒步详情数据字段列表。 |

#### indoorCycling

室内骑行数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 室内骑行子数据类型。 |

#### Model

type Model = healthModels.IndoorCycling

室内骑行锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.IndoorCycling](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#indoorcycling) | 室内骑行锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.CyclingSummary

室内骑行统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingsummary) | 室内骑行统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CyclingDetail

室内骑行详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingdetail) | 室内骑行详情数据字段列表。 |

#### indoorRunning

室内跑步数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 室内跑步子数据类型。 |

#### Model

type Model = healthModels.IndoorRunning

室内跑步锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.IndoorRunning](#indoorrunning) | 室内跑步锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.RunningSummary

室内跑步统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningsummary) | 室内跑步统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RunningDetail

室内跑步详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningdetail) | 室内跑步详情数据字段列表。 |

#### indoorWalking

室内步行数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 室内步行子数据类型。 |

#### Model

type Model = healthModels.IndoorWalking

室内步行锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.IndoorWalking](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#indoorwalking) | 室内步行锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.WalkingSummary

室内步行统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingsummary) | 室内步行统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.WalkingDetail

室内步行详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingdetail) | 室内步行详情数据字段列表。 |

#### jumpingRope

跳绳数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 跳绳子数据类型。 |

#### Model

type Model = healthModels.JumpingRope

跳绳锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.JumpingRope](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#jumpingrope) | 跳绳锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.JumpingRopeSummary

跳绳统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.JumpingRopeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#jumpingropesummary) | 跳绳统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.JumpingRopeDetail

跳绳详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.JumpingRopeDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#jumpingropedetail) | 跳绳详情数据字段列表。 |

#### mountainHike

登山数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 登山子数据类型。 |

#### Model

type Model = healthModels.MountainHike

登山锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.MountainHike](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#mountainhike) | 登山锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.MountainHikeSummary

登山统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.MountainHikeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#mountainhikesummary) | 登山统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.MountainHikeDetail

登山详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.MountainHikeDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#mountainhikedetail) | 登山详情数据字段列表。 |

#### openWaterSwim

开放水域游泳数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 开放水域游泳子数据类型。 |

#### Model

type Model = healthModels.OpenWaterSwim

开放水域游泳锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.OpenWaterSwim](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#openwaterswim) | 开放水域游泳锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.OpenWaterSwimSummary

开放水域游泳统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OpenWaterSwimSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#openwaterswimsummary) | 开放水域游泳统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.OpenWaterSwimDetail

开放水域游泳详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OpenWaterSwimDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#openwaterswimdetail) | 开放水域游泳详情数据字段列表。 |

#### poolSwim

泳池游泳数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 泳池游泳子数据类型。 |

#### Model

type Model = healthModels.PoolSwim

泳池游泳锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.PoolSwim](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#poolswim) | 泳池游泳锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.PoolSwimSummary

泳池游泳统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PoolSwimSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#poolswimsummary) | 泳池游泳统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PoolSwimDetail

泳池游泳详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PoolSwimDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#poolswimdetail) | 泳池游泳详情数据字段列表。 |

#### rower

划船机数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 划船机子数据类型。 |

#### Model

type Model = healthModels.Rower

划船机锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Rower](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#rower) | 划船机锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.RowerSummary

划船机统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RowerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowersummary) | 划船机统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RowerDetail

划船机详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RowerDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowerdetail) | 划船机详情数据字段列表。 |

#### rowing

赛艇数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 赛艇子数据类型。 |

#### Model

type Model = healthModels.Rowing

赛艇锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Rowing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#rowing) | 赛艇锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.RowingSummary

赛艇统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RowingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowingsummary) | 赛艇统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RowingDetail

赛艇详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RowingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowingdetail) | 赛艇详情数据字段列表。 |

#### running

户外跑步数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外跑步子数据类型。 |

#### Model

type Model = healthModels.Running

户外跑步锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Running](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#running) | 户外跑步锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.RunningSummary

户外跑步统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningsummary) | 户外跑步统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RunningDetail

户外跑步详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningdetail) | 户外跑步详情数据字段列表。 |

#### scubaDiving

水肺潜水数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 水肺潜水子数据类型。 |

#### Model

type Model = healthModels.ScubaDiving

水肺潜水锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.ScubaDiving](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#scubadiving) | 水肺潜水锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.ScubaDivingSummary

水肺潜水统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.ScubaDivingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#scubadivingsummary) | 水肺潜水统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.ScubaDivingDetail

水肺潜水详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.ScubaDivingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#scubadivingdetail) | 水肺潜水详情数据字段列表。 |

#### skiing

滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 滑雪子数据类型。 |

#### Model

type Model = healthModels.Skiing

滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Skiing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#skiing) | 滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.SkiingSummary

滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skiingsummary) | 滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SkiingDetail

滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skiingdetail) | 滑雪详情数据字段列表。 |

#### sled

滑雪橇数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 滑雪橇子数据类型。 |

#### Model

type Model = healthModels.Sled

滑雪橇锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Sled](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#sled) | 滑雪橇锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.SledSummary

滑雪橇统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SledSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#sledsummary) | 滑雪橇统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SledDetail

滑雪橇详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SledDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#sleddetail) | 滑雪橇详情数据字段列表。 |

#### snowboarding

单板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 单板滑雪子数据类型。 |

#### Model

type Model = healthModels.Snowboarding

单板滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Snowboarding](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#snowboarding) | 单板滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.SnowboardingSummary

单板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SnowboardingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#snowboardingsummary) | 单板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SnowboardingDetail

单板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SnowboardingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#snowboardingdetail) | 单板滑雪详情数据字段列表。 |

#### spinning

动感单车数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 动感单车子数据类型。 |

#### Model

type Model = healthModels.Spinning

动感单车锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Spinning](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#spinning) | 动感单车锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.CyclingSummary

动感单车统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingsummary) | 动感单车统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CyclingDetail

动感单车详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CyclingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cyclingdetail) | 动感单车详情数据字段列表。 |

#### sports

其他运动数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| AEROBICS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 健美操 |
| AIR_WALKER | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 漫步机 |
| ARCHERY | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 射箭 |
| BADMINTON | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 羽毛球 |
| BALLET | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 芭蕾舞 |
| BASEBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 棒球 |
| BEACH_SOCCER | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 沙滩足球 |
| BEACH_VOLLEYBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 沙滩排球 |
| BELLY_DANCE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 肚皮舞 |
| BODY_COMBAT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 搏击操 |
| BOWLING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 保龄球 |
| BOXING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 拳击 |
| BUNGEE_JUMPING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 蹦极 |
| CANOEING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 皮划艇 |
| CORE_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 核心训练 |
| CRICKET | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 板球 |
| CROSS_COUNTRY_SKIING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 越野滑雪 |
| CROSS_FIT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | Cross fit |
| CURLING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 冰壶 |
| DANCE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 舞蹈 |
| DARTS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 飞镖 |
| DODGE_BALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 躲避球 |
| DRAGON_BOAT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 龙舟 |
| DRIFTING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 漂流 |
| ESPORTS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 电子竞技 |
| FENCING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 击剑 |
| FISHING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 钓鱼 |
| FREE_SPARRING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 自由搏击 |
| FREE_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 自由训练 |
| FRISBEE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 飞盘 |
| FUNCTIONAL_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 功能性训练 |
| GATEBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 门球 |
| HANDBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 手球 |
| HIIT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | HIIT |
| HOCKEY | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 曲棍球 |
| HORSE_RIDING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 骑马 |
| HULA_HOOP | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 呼啦圈 |
| HUNTING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 对战游戏 |
| ICE_HOCKEY | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 冰球 |
| JAZZ_DANCE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 爵士舞 |
| KARATE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 空手道 |
| KENDO | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 剑道 |
| KITE_FLYING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 放风筝 |
| LATIN_DANCE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 拉丁舞 |
| MARTIAL_ARTS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 武术 |
| MOTORBOAT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 摩托艇 |
| OBSTACLE_RACE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 障碍赛 |
| ORIENTEERING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 定向越野 |
| PADEL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 笼式网球 |
| PARACHUTE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 跳伞 |
| PARALLEL_BARS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 双杠 |
| PARKOUR | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 跑酷 |
| PHYSICAL_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 体能训练 |
| PILATES | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 普拉提 |
| PLAYGROUND_RACE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 操场赛跑 |
| PLAZA_DANCING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 广场舞 |
| POOL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 台球 |
| RACING_CAR | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 赛车 |
| ROCK_CLIMBING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 攀岩 |
| ROLLER_SKATING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 轮滑 |
| RUGBY | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 橄榄球 |
| SAILBOAT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 帆船 |
| SENSE_SPORT | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 体感运动 |
| SEPAKTAKRAW | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 藤球 |
| SHUTTLECOCK | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 毽球 |
| SINGLE_BAR | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 单杠 |
| SKATEBOARD | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 滑板 |
| SKATING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 滑冰 |
| SNOWMOBILE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 雪地摩托 |
| SOCCER | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 足球 |
| SOFTBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 垒球 |
| SQUASH | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 壁球 |
| STAIR_CLIMBING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 爬楼 |
| STEPPER | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 踏步机 |
| STREET_DANCE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 街舞 |
| STRENGTH_TRAINING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 力量训练 |
| SUP | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 桨板冲浪 |
| SURFING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 冲浪 |
| SWINGING | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 秋千 |
| TABLE_TENNIS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 乒乓球 |
| TAEKWONDO | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 跆拳道 |
| TAI_CHI | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 太极拳 |
| TENNIS | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 网球 |
| TRIATHLON | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 铁人三项 |
| TUG_OF_WAR | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 拔河 |
| VOLLEYBALL | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 排球 |
| YOGA | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 瑜伽 |

#### Model

type Model = healthModels.Sports

通用锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Sports](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#sports) | 通用锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.SportsSummary

通用统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SportsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#sportssummary) | 通用统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SportsDetail

通用详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SportsDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#sportsdetail) | 通用详情数据字段列表。 |

#### trailRunning

越野跑数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 越野跑子数据类型。 |

#### Model

type Model = healthModels.TrailRunning

越野跑锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.TrailRunning](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#trailrunning) | 越野跑锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.RunningSummary

越野跑统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningsummary) | 越野跑统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.RunningDetail

越野跑详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.RunningDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningdetail) | 越野跑详情数据字段列表。 |

#### walking

户外步行数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外步行子数据类型。 |

#### Model

type Model = healthModels.Walking

户外步行锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Walking](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#walking) | 户外步行锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.WalkingSummary

户外步行统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingsummary) | 户外步行统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.WalkingDetail

户外步行详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 5.0.0(12)

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.WalkingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#walkingdetail) | 户外步行详情数据字段列表。 |

#### OutdoorSnowboard

户外单板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外单板滑雪子数据类型。 |

#### Model

type Model = healthModels.OutdoorSnowboard

户外单板滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.OutdoorSnowboard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#outdoorsnowboard) | 户外单板滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.OutdoorSnowboardSummary

户外单板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSnowboardSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#outdoorsnowboardsummary) | 户外单板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.OutdoorSnowboardDetail

户外单板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSnowboardDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#outdoorsnowboarddetail) | 户外单板滑雪详情数据字段列表。 |

#### OutdoorSkiing

户外双板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 户外双板滑雪子数据类型。 |

#### Model

type Model = healthModels.OutdoorSkiing

户外双板滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.OutdoorSkiing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#outdoorskiing) | 户外双板滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.OutdoorSkiingSummary

户外双板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#outdoorskiingsummary) | 户外双板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.OutdoorSkiingDetail

户外双板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.OutdoorSkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#outdoorskiingdetail) | 户外双板滑雪详情数据字段列表。 |

#### IndoorSnowboard

室内单板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 室内单板滑雪子数据类型。 |

#### Model

type Model = healthModels.IndoorSnowboard

室内单板滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.IndoorSnowboard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#indoorsnowboard) | 室内单板滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.IndoorSnowboardSummary

室内单板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSnowboardSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#indoorsnowboardsummary) | 室内单板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.IndoorSnowboardDetail

室内单板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSnowboardDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#indoorsnowboarddetail) | 室内单板滑雪详情数据字段列表。 |

#### IndoorSkiing

室内双板滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 室内双板滑雪子数据类型。 |

#### Model

type Model = healthModels.IndoorSkiing

室内双板滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.IndoorSkiing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#indoorskiing) | 室内双板滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.IndoorSkiingSummary

室内双板滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#indoorskiingsummary) | 室内双板滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.IndoorSkiingDetail

室内双板滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.IndoorSkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#indoorskiingdetail) | 室内双板滑雪详情数据字段列表。 |

#### CrossCountrySkiing

越野滑雪数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 越野滑雪子数据类型。 |

#### Model

type Model = healthModels.CrossCountrySkiing

越野滑雪锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.CrossCountrySkiing](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#crosscountryskiing) | 越野滑雪锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.CrossCountrySkiingSummary

越野滑雪统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CrossCountrySkiingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#crosscountryskiingsummary) | 越野滑雪统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.CrossCountrySkiingDetail

越野滑雪详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.CrossCountrySkiingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#crosscountryskiingdetail) | 越野滑雪详情数据字段列表。 |

#### SkiMountaineering

滑雪登山数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 滑雪登山子数据类型。 |

#### Model

type Model = healthModels.SkiMountaineering

滑雪登山锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.SkiMountaineering](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#skimountaineering) | 滑雪登山锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.SkiMountaineeringSummary

滑雪登山统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiMountaineeringSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skimountaineeringsummary) | 滑雪登山统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.SkiMountaineeringDetail

滑雪登山详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.SkiMountaineeringDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skimountaineeringdetail) | 滑雪登山详情数据字段列表。 |

#### Padel

笼式网球数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 笼式网球子数据类型。 |

#### Model

type Model = healthModels.Padel

笼式网球锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Padel](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#padel) | 笼式网球锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.PadelSummary

笼式网球统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PadelSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#padelsummary) | 笼式网球统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PadelDetail

笼式网球详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PadelDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#padeldetail) | 笼式网球详情数据字段列表。 |

#### Pilates

普拉提数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 普拉提子数据类型。 |

#### Model

type Model = healthModels.Pilates

普拉提锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.Pilates](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#pilates) | 普拉提锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.PilatesSummary

普拉提统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PilatesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#pilatessummary) | 普拉提统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.PilatesDetail

普拉提详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.PilatesDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#pilatesdetail) | 普拉提详情数据字段列表。 |

#### FreeTraining

自由训练数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 自由训练子数据类型。 |

#### Model

type Model = healthModels.FreeTraining

自由训练锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.FreeTraining](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#freetraining) | 自由训练锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.FreeTrainingSummary

自由训练统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.FreeTrainingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#freetrainingsummary) | 自由训练统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.FreeTrainingDetail

自由训练详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.FreeTrainingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#freetrainingdetail) | 自由训练详情数据字段列表。 |

#### StrengthTraining

力量训练数据类型常量及数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 名称 | 类型 | 说明 |
| --- | --- | --- |
| EXERCISE_TYPE | [healthStore.SubDataType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#subdatatype) | 力量训练子数据类型。 |

#### Model

type Model = healthModels.StrengthTraining

力量训练锻炼记录数据模型。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthModels.StrengthTraining](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthmodels#strengthtraining) | 力量训练锻炼记录数据模型。 |

#### SummaryFields

type SummaryFields = healthFields.StrengthTrainingSummary

力量训练统计数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StrengthTrainingSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strengthtrainingsummary) | 力量训练统计数据字段列表。 |

#### DetailFields

type DetailFields = healthFields.StrengthTrainingDetail

力量训练详情数据字段列表。

**系统能力：** SystemCapability.Health.HealthStore

**起始版本：** 26.0.1

**模型约束：** 此接口仅可在Stage模型下使用。

| 类型 | **说明** |
| --- | --- |
| [healthFields.StrengthTrainingDetail](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strengthtrainingdetail) | 力量训练详情数据字段列表。 |
