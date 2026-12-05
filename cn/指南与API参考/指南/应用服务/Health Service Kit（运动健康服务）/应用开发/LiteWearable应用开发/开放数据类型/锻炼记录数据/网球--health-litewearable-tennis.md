---
title: "网球"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-tennis
fileName: health-litewearable-tennis
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > LiteWearable应用开发 > 开放数据类型 > 锻炼记录数据"
updated: "2026-11-30 07:09:29"
---
# 网球

从API版本6.1.1(24)开始，支持该数据类型开放。

网球相关锻炼记录类型如下：

| **锻炼记录子类型常量** | **描述** | 数据来源 |
| --- | --- | --- |
| [exerciseSequenceHelper.tennis.EXERCISE_TYPE](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#常量-2) | 网球 | 轻量级智能穿戴（运动表） |

#### 关联的统计数据说明

字段定义：[exerciseSequenceHelper.tennis.SummaryFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-1)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| startTime | 运动开始时间，Unix时间戳，单位：ms。 | number | M |
| totalTime | 运动总时长，单位：s。 | number | M |
| targetDuration | 目标运动时长，单位：s，默认值：0。 | number | O |
| avgHeartRate | 运动全程平均心率，单位：bpm，默认值：0。 | number | O |
| maxHeartRate | 运动过程最高心率，单位：bpm，默认值：0。 | number | O |
| mHeartrateZoneType | 心率区间类型，0为最大心率区间，1为储备心率区间，默认值：0。 | number | O |
| startHeartRate | 恢复心率测量初始时的心率，单位：bpm，默认值：0。 | number | O |
| endHeartRate | 恢复心率测量结束时的心率，单位：bpm，默认值：0。 | number | O |
| loadPeakLevel | 运动负荷峰值等级，等级越大运动效果越好，默认值：0。 | number | O |
| aerobicTrainingStress | 有氧训练压力值，量化有氧运动负荷程度，取值范围：[0.0, 5.0]，默认值：0。 | number | O |
| anaerobicTrainingStress | 无氧训练压力值，量化无氧运动负荷程度，取值范围：[0.0, 5.0]，默认值：0。 | number | O |
| recoveryTime | 预估恢复时间，单位：h，默认值：0。 | number | O |
| totalCalories | 运动消耗总热量，包含基础代谢与活动消耗，单位：cal，取值范围：(0, ∞)。 | number | M |
| activeCalorie | 运动主动消耗的热量，不含基础代谢，单位：cal，取值范围：(0, ∞)。 | number | M |
| forehand | 所有正手方向的击球次数，默认值：0。 | number | O |
| forehandTopspin | 正手上旋球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| forehandFlat | 正手平击次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| forehandBackspin | 正手削球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| forehandVolley | 正手截击次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| forehandSmash | 正手高压球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| backhand | 所有反手方向的击球次数，默认值：0。 | number | O |
| backhandTopspin | 反手上旋球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| backhandBackspin | 反手削球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| backhandVolley | 反手截击次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| backhandSmash | 反手高压球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| swingTimes | 总挥拍次数(包含所有正手发球，正手击球，反手击球次数)。 | number | M |
| maxContinuousRally | 最长连续击球次数。 | number | M |
| serve | 发球次数，取值范围：[0,10000]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| avgShotSpeed | 平均挥拍速度，单位：km/h，取值范围：[0,500]，默认值：0。 **起始版本：** 26.0.1 | number | O |
| maxShotSpeed | 最大挥拍速度，单位：km/h，取值范围：[0,500]，默认值：0。 **起始版本：** 26.0.1 | number | O |

#### 关联的明细数据说明

字段定义：[exerciseSequenceHelper.tennis.DetailFields](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-1)

| **字段**列表 | 描述 | **类型** | 可选/必选 |
| --- | --- | --- | --- |
| exerciseHeartRate | 运动心率详情 | [ExerciseHeartRate](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | O |
