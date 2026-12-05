---
title: "划船机"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-rower
fileName: health-rower
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:30"
---
# 划船机

#### 划船机

#### 划船机相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.rower.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-20) | 划船机 | 划船机等专业设备 |

#### 划船机关联的统计数据说明

字段定义：[exerciseSequenceHelper.rower.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-19)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| rowerFeature | 划船机特征数据 | [RowerFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowerfeature) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| distance | 距离统计 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
| speed | 速度统计 | [SpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speedsummary) | O |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
| resistance | 阻力统计 | [ResistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#resistancesummary) | O |
| power | 功率统计 | [PowerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#powersummary) | O |
| strokeRate | 桨频统计 | [StrokeRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strokeratesummary) | O |

#### 划船机关联的明细数据说明

字段定义：[exerciseSequenceHelper.rower.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-19)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
| power | 功率详情 | [Power](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#power)[] | O |
| resistance | 阻力详情 | [Resistance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#resistance)[] | O |
| strokeRate | 桨频详情 | [StrokeRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strokerate)[] | O |

#### 赛艇

#### 赛艇相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.rowing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-21) | 赛艇 | 手环、手表 |

#### 赛艇关联的统计数据说明

字段定义：[exerciseSequenceHelper.rowing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-20)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| rowingFeature | 赛艇特征数据 | [RowingFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#rowingfeature) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| distance | 距离统计 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
| strokeRate | 桨频统计 | [StrokeRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strokeratesummary) | O |

#### 赛艇关联的明细数据说明

字段定义：[exerciseSequenceHelper.rowing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-20)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| strokeRate | 桨频详情 | [StrokeRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#strokerate)[] | O |
