---
title: "篮球"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-basketball
fileName: health-basketball
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 篮球

篮球相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.basketball.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-2) | 篮球 | 篮球精灵手环 |

#### 关联的统计数据说明

- 字段定义：exerciseSequenceHelper.basketball.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| basketballFeature | 篮球特征数据 | [BasketballFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#basketballfeature) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| jump | 跳跃统计 | [JumpSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#jumpsummary) | M |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 关联的明细数据说明

- 字段定义：exerciseSequenceHelper.basketball.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| jump | 跳跃详情 | [Jump](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#jump)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
