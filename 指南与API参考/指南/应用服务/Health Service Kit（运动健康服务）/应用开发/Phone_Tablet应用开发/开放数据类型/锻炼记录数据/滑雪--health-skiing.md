---
title: "滑雪"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-skiing
fileName: health-skiing
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:30"
---
# 滑雪

#### 冬季两项

#### 冬季两项相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.biathlon.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-3) | 冬季两项 | 手环、手表 |

#### 冬季两项关联的统计数据说明

- 字段定义：exerciseSequenceHelper.biathlon.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 冬季两项关联的明细数据说明

- 字段定义：exerciseSequenceHelper.biathlon.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |

#### 滑雪

#### 滑雪相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.skiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-24) | 滑雪 | 手环、手表 |

#### 滑雪关联的统计数据说明

- 字段定义：exerciseSequenceHelper.skiing.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| distance | 距离统计 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| skiingFeature | 滑雪特征数据 | [SkiingFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skiingfeature) | M |
| altitude | 海拔统计 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 滑雪关联的明细数据说明

- 字段定义：exerciseSequenceHelper.skiing.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
| location | 位置详情 | [Location](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#location)[] | O |
| altitude | 海拔详情 | [Altitude](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitude)[] | O |

#### 单板滑雪

#### 单板滑雪相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.snowboarding.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-26) | 单板滑雪 | 手环、手表 |

#### 单板滑雪关联的统计数据说明

- 字段定义：exerciseSequenceHelper.snowboarding.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| distance | 距离统计 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| snowboardingFeature | 单板滑雪特征数据 | [SnowboardingFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#snowboardingfeature) | M |
| altitude | 海拔统计 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 单板滑雪关联的明细数据说明

- 字段定义：exerciseSequenceHelper.snowboarding.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
| location | 位置详情 | [Location](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#location)[] | O |
| altitude | 海拔详情 | [Altitude](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitude)[] | O |

#### 滑雪橇

#### 滑雪橇相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.sled.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-25) | 滑雪橇 | 手环、手表 |

#### 滑雪橇关联的统计数据说明

- 字段定义：exerciseSequenceHelper.sled.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 滑雪橇关联的明细数据说明

- 字段定义：exerciseSequenceHelper.sled.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
