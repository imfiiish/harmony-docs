---
title: "跳绳"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-jumping-rope
fileName: health-jumping-rope
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Phone/Tablet应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 跳绳

跳绳相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.jumpingRope.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-16) | 跳绳 | AI跳绳、智能跳绳设备 |

#### 关联的统计数据说明

- 字段定义：exerciseSequenceHelper.jumpingRope.SummaryFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| jumpingRopeFeature | 跳绳特征数据 | [JumpingRopeFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#jumpingropefeature) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| skipSpeed | 跳跃速度统计 | [SkipSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skipspeedsummary) | M |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |

#### 关联的明细数据说明

- 字段定义：exerciseSequenceHelper.jumpingRope.DetailFields

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| skipSpeed | 跳跃速度详情 | [SkipSpeed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skipspeed)[] | O |
