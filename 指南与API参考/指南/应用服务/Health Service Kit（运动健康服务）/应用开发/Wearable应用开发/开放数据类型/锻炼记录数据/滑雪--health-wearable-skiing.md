---
title: "滑雪"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-skiing
fileName: health-wearable-skiing
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 滑雪

从API版本26.0.1开始，支持该数据类型开放。

滑雪相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.outdoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-31) | 户外单板 | 智能穿戴（智能表） |
| [exerciseSequenceHelper.outdoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-32) | 户外双板 | 智能穿戴（智能表） |
| [exerciseSequenceHelper.indoorSnowboard.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-33) | 室内单板 | 智能穿戴（智能表） |
| [exerciseSequenceHelper.indoorSkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-34) | 室内双板 | 智能穿戴（智能表） |
| [exerciseSequenceHelper.crossCountrySkiing.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-35) | 越野滑雪 | 智能穿戴（智能表） |
| [exerciseSequenceHelper.skiMountaineering.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#常量-36) | 滑雪登山 | 智能穿戴（智能表） |

#### 关联的统计数据说明

- 户外单板字段定义：[exerciseSequenceHelper.outdoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-30)
- 户外双板字段定义：[exerciseSequenceHelper.outdoorSkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-31)
  | **字段**列表 | 描述 | **类型** | 可选/必选 |
  | --- | --- | --- | --- |
  | skiDuration | 滑雪时长统计。 | [SkiDurationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skidurationsummary) | O |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | O |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | O |
  | tripTimes | 滑雪趟数统计。 | [SkiTripTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitriptimesummary) | O |
  | incline | 滑雪坡度统计。 | Omit<[InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#inclinesummary), ‘avgSlopeDegree’ \|‘avgUphillSlope’ \| ‘avgDownhillSlope’> | O |
  | turns | 转弯统计。 | Omit<[TurnsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#turnssummary), ‘totalTurnNumber’> | O |
  | gForce | G-Force统计。 | [GForceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#gforcesummary) | O |
  | altitude | 海拔统计。 | Omit<[AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary), ‘totalAscent’> | O |
  | skiPisteRegion | 雪道区域统计。 | [SkiPisteRegionSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skipisteregionsummary) | O |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | O |
  | runwayRatio | 雪道统计。 | [RunwayRatioSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#runwayratiosummary) | O |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | O |
- 室内单板字段定义：[exerciseSequenceHelper.indoorSnowboard.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-32)
- 室内双板字段定义：[exerciseSequenceHelper.indoorSkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-33)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | skiDuration | 滑雪时长统计。 | [SkiDurationSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skidurationsummary) | O |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | O |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | O |
  | tripTimes | 滑雪趟数统计。 | [SkiTripTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitriptimesummary) | O |
  | incline | 滑雪坡度统计。 | Omit<[InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#inclinesummary), ‘avgSlopeDegree’ \| ‘avgUphillSlope’ \| ‘avgDownhillSlope’> | O |
  | turns | 转弯统计。 | Omit<[TurnsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#turnssummary), ‘totalTurnNumber’> | O |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | O |
- 越野滑雪字段定义：[exerciseSequenceHelper.crossCountrySkiing.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-34)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | O |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | O |
  | altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | O |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | O |
- 滑雪登山字段定义：[exerciseSequenceHelper.skiMountaineering.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#summaryfields-35)
  | **字段**列表 | 描述 | 类型 | 可选/必选 |
  | --- | --- | --- | --- |
  | exerciseHeartRate | 运动心率统计。 | [ExerciseHeartRateSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartratesummary) | O |
  | heartRateZone | 心率区间统计。 | [HeartRateZonesSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#heartratezonessummary) | O |
  | trainingLoad | 训练负荷统计。 | [TrainingLoadSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingloadsummary) | O |
  | trainingStress | 训练压力统计。 | [TrainingStressSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#trainingstresssummary) | O |
  | recoveryTime | 恢复时间统计。 | [RecoveryTimeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#recoverytimesummary) | O |
  | calorie | 热量统计。 | [CalorieSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#caloriesummary) | O |
  | distance | 距离统计。 | [DistanceSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#distancesummary) | O |
  | speed | 滑雪速度统计。 | [SkiSpeedSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skispeedsummary) | O |
  | incline | 滑雪坡度统计。 | Omit<[InclineSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#inclinesummary), ‘maxSlopeDegree’ \| ‘avgSlopeDegree’> | O |
  | altitude | 海拔统计。 | [AltitudeSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#altitudesummary) | O |
  | temperature | 温度统计。 | [TemperatureSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#temperaturesummary) | O |
  | skiTechStats | 滑雪技术数据统计。 | [SkiTechStatsSummary](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#skitechstatssummary) | O |

#### 关联的明细数据说明

- 户外单板字段定义：[exerciseSequenceHelper.outdoorSnowboard.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-30)
- 户外双板字段定义：[exerciseSequenceHelper.outdoorSkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-31)
- 室内单板字段定义：[exerciseSequenceHelper.indoorSnowboard.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-32)
- 室内双板字段定义：[exerciseSequenceHelper.indoorSkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-33)
- 越野滑雪字段定义：[exerciseSequenceHelper.crossCountrySkiing.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-34)
- 滑雪登山字段定义：[exerciseSequenceHelper.skiMountaineering.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper#detailfields-35)
  | **字段**列表 | 描述 | **类型** | 可选/必选 |
  | --- | --- | --- | --- |
  | exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields#exerciseheartrate)[] | O |
