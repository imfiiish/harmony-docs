---
title: "滑雪"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-skiing
fileName: health-litewearable-skiing
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > LiteWearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:30"
---
# 滑雪

从API版本26.0.1开始，支持该数据类型开放。

滑雪相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.outdoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-7) | 户外单板 | 轻量级智能穿戴（运动表） |
| [exerciseSequenceHelper.outdoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-8) | 户外双板 | 轻量级智能穿戴（运动表） |
| [exerciseSequenceHelper.indoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-9) | 室内单板 | 轻量级智能穿戴（运动表） |
| [exerciseSequenceHelper.indoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-10) | 室内双板 | 轻量级智能穿戴（运动表） |
| [exerciseSequenceHelper.crossCountrySkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-11) | 越野滑雪 | 轻量级智能穿戴（运动表） |
| [exerciseSequenceHelper.skiMountaineering.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-12) | 滑雪登山 | 轻量级智能穿戴（运动表） |

#### 关联的统计数据说明

- 户外单板字段定义：[exerciseSequenceHelper.outdoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-6)
- 户外双板字段定义：[exerciseSequenceHelper.outdoorSkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-7)
  | **字段**列表 | 描述 | **类型** | 可选/必选 |
  | --- | --- | --- | --- |
  | skiDuration | 滑雪时长统计。 | [SkiDurationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skidurationsummary) | M |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | M |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | M |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | M |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | M |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | M |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | M |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | M |
  | tripTimes | 滑雪趟数统计。 | [SkiTripTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitriptimesummary) | M |
  | incline | 滑雪坡度统计。 | [InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary) | M |
  | turns | 转弯统计。 | [TurnsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#turnssummary) | M |
  | gForce | G-Force统计。 | [GForceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#gforcesummary) | M |
  | altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | M |
  | skiPisteRegion | 雪道区域统计。 | [SkiPisteRegionSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skipisteregionsummary) | M |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | M |
  | runwayRatio | 雪道统计。 | [RunwayRatioSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#runwayratiosummary) | M |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | M |
- 室内单板字段定义：[exerciseSequenceHelper.indoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-8)
- 室内双板字段定义：[exerciseSequenceHelper.indoorSkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-9)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | skiDuration | 滑雪时长统计。 | [SkiDurationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skidurationsummary) | M |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | M |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | M |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | M |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | M |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | M |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | M |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | M |
  | tripTimes | 滑雪趟数统计。 | [SkiTripTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitriptimesummary) | M |
  | incline | 滑雪坡度统计。 | Omit<[InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary), ‘avgSlopeDegree’ \|‘avgUphillSlope’ \| ‘avgDownhillSlope’> | M |
  | turns | 转弯统计。 | Omit<[TurnsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#turnssummary), ‘totalTurnNumber’> | M |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | M |
- 越野滑雪字段定义：[exerciseSequenceHelper.crossCountrySkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-10)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | 字段列表 | 描述 | 类型 | 可选/必选 |
  | -------- | -------- | -------- | -------- |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | M |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | M |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | M |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | M |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | M |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | M |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | M |
  | altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | M |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | M |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | M |
- 滑雪登山字段定义：[exerciseSequenceHelper.skiMountaineering.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-11)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#heartratezonessummary) | M |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingloadsummary) | M |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#trainingstresssummary) | M |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#recoverytimesummary) | M |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#caloriesummary) | M |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#distancesummary) | M |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skispeedsummary) | M |
  | incline | 滑雪坡度统计。 | Omit<[InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#inclinesummary), maxSlopeDegree \| avgSlopeDegree> | M |
  | altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#altitudesummary) | M |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#temperaturesummary) | M |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#skitechstatssummary) | M |

#### 关联的明细数据说明

- 户外单板字段定义：[exerciseSequenceHelper.outdoorSnowboard.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-6)
- 户外双板字段定义：[exerciseSequenceHelper.outdoorSkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-7)
- 室内单板字段定义：[exerciseSequenceHelper.indoorSnowboard.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-8)
- 室内双板字段定义：[exerciseSequenceHelper.indoorSkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-9)
- 越野滑雪字段定义：[exerciseSequenceHelper.crossCountrySkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-10)
- 滑雪登山字段定义：[exerciseSequenceHelper.skiMountaineering.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-11)
  | **字段**列表 | 描述 | **类型** | 可选/必选 |
  | --- | --- | --- | --- |
  | exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
