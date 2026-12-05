---
title: "户外骑行"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-cycling
fileName: health-wearable-cycling
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 户外骑行

从API版本5.1.1(19)开始，支持该数据类型开放。

户外骑行相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.cycling.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-7) | 户外骑行 | 智能穿戴（智能表） |

#### 关联的统计数据说明

字段定义：[exerciseSequenceHelper.cycling.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-6)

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
| resistance | 阻力统计 | [ResistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#resistancesummary) | O |
| pedalingCadence | 踏频统计 | [PedalingCadenceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#pedalingcadencesummary) | O |
| power | 功率统计 | [PowerSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#powersummary) | O |
| altitude | 海拔统计 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
| location | 位置统计 | [LocationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#locationsummary) | O |

#### 关联的明细数据说明

字段定义：[exerciseSequenceHelper.cycling.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-6)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
| speed | 速度详情 | [Speed](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#speed)[] | O |
| pedalingCadence | 踏频详情 | [PedalingCadence](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#pedalingcadence)[] | O |
| power | 功率详情 | [Power](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#power)[] | O |
| location | 位置详情 | [Location](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#location)[] | O |
| altitude | 海拔详情 | [Altitude](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitude)[] | O |
| resistance | 阻力详情 | [Resistance](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#resistance)[] | O |
