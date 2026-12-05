---
title: "户外跑步"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-running
fileName: health-wearable-running
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 户外跑步

从API版本5.1.1(19)开始，支持该数据类型开放。

户外跑步相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.running.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-22) | 户外跑步 | 智能穿戴（智能表） |

#### 关联的统计数据说明

字段定义：[exerciseSequenceHelper.running.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-21)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| distance | 距离统计 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | M |
| calorie | 热量统计 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | M |
| speed | 速度统计 | [SpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speedsummary) | M |
| exerciseHeartRate | 运动心率统计 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
| trainingLoad | 训练负荷统计。 **起始版本：** 26.0.1。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
| trainingStress | 训练压力统计。 **起始版本：** 26.0.1。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
| recoveryTime | 恢复时间统计。 **起始版本：** 26.0.1。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
| heartRateZone | 心率区间统计。 **起始版本：** 26.0.1。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
| step | 步数统计 | [StepSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#stepsummary) | O |
| cadence | 步频统计 | [CadenceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cadencesummary) | O |
| altitude | 海拔统计 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
| location | 位置统计 | [LocationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#locationsummary) | O |
| runningForm | 跑姿统计 | [RunningFormSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningformsummary) | O |
| runningFeature | 跑步特征数据 | [RunningFeature](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningfeature) | O |
| analogPower | 模拟功率统计。 **起始版本：** 26.0.1。 | [AnalogPowerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#analogpowersummary) | O |
| runPaceZone | 配速区间统计。 **起始版本：** 26.0.1。 | [RunPaceZoneSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runpacezonesummary) | O |

#### 关联的明细数据说明

字段定义：[exerciseSequenceHelper.running.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-21)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
| cadence | 步频详情 | [Cadence](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#cadence)[] | O |
| runningForm | 跑姿详情 | [RunningForm](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runningform)[] | O |
| location | 位置详情 | [Location](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#location)[] | O |
| altitude | 海拔详情 | [Altitude](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitude)[] | O |
