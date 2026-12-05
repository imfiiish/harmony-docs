---
title: "笼式网球"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-padel
fileName: health-wearable-padel
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:30"
---
# 笼式网球

从API版本26.0.1开始，支持该数据类型开放。

笼式网球相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.padel.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-37) | 笼式网球 | 智能穿戴（智能表） |

#### 关联的统计数据说明

字段定义：[exerciseSequenceHelper.padel.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-36)

| **字段**列表 | 描述 | 类型 | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
| heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
| trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
| trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
| recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
| calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | O |
| serve | 发球统计。 | [ServeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#servesummary) | O |
| swingSpeed | 挥拍速度统计。 | [SwingSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#swingspeedsummary) | O |
| padelFeature | 笼式网球特征统计。 | [PadelFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#padelfeature) | O |
| techStats | 技术数据统计。 | [TechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#techstatssummary) | O |
| scoreStats | 得分数据统计。 | [ScoreStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#scorestatssummary) | O |

#### 关联的明细数据说明

字段定义：[exerciseSequenceHelper.padel.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-36)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
