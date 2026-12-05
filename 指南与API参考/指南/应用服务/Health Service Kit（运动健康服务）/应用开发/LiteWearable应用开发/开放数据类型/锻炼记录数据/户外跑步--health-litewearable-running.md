---
title: "户外跑步"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-running
fileName: health-litewearable-running
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > LiteWearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 户外跑步

从API版本26.0.1开始，支持该数据类型开放。

户外跑步相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.running.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-14) | 户外跑步 | 轻量级智能穿戴（运动表） |

#### 关联的统计数据说明

字段定义：[exerciseSequenceHelper.running.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-13)

| **字段**列表 | 描述 | 类型 | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | O |
| heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | M |
| trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | M |
| trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | M |
| recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | M |
| calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | M |
| speed | 速度统计。 | [SpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#speedsummary) | M |
| cadence | 步频统计。 | [CadenceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#cadencesummary) | M |
| step | 步数统计。 | [StepSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#stepsummary) | M |
| altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | M |
| distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | M |
| analogPower | 模拟功率统计。 | [AnalogPowerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#analogpowersummary) | O |
| runningForm | 跑姿统计。 | [RunningFormSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#runningformsummary) | O |
| runPaceZone | 配速区间统计。 | [RunPaceZoneSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#runpacezonesummary) | O |

#### 关联的明细数据说明

字段定义：[exerciseSequenceHelper.running.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-13)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | O |
