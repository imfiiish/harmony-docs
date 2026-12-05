---
title: "exerciseRealtimeHelper (实时运动数据类型常量)(Lite)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-exerciserealtimehelper-lite
fileName: health-api-exerciserealtimehelper-lite
lang: cn
section: "指南与API参考 > API参考 > 应用服务 > Health Service Kit（运动健康服务） > ArkTS API > 运动健康数据类型常量及模型定义"
updated: "2026-11-30 07:17:14"
---
# exerciseRealtimeHelper (实时运动数据类型常量)(Lite)

本模块提供实时运动数据类型常量。

**起始版本：** 6.1.1(24)

#### 导入模块

```
import healthStore  from '@hms.health.store';
```

此模块为healthStore子模块，需通过healthStore.exerciseRealtimeHelper方式使用。

#### 常量

**系统能力：** SystemCapability.Health.HealthStore.Lite

**起始版本：** 6.1.1(24)

**模型约束：** 此接口仅可在FA模型下使用。

| 名称 | 类型 | 只读 | 说明 |
| --- | --- | --- | --- |
| REALTIME_KEY_ACTIVE_TIME | string | 是 | 锻炼时长（运动过程中身体处于活跃状态时长），单位：s 。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_AEROBIC_TRAINING_STRESS | string | 是 | 单次运动对身体有氧系统产生的训练刺激等级，刺激等级越高刺激取值越大，取值范围：[0.0, 5.0]。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_ANAEROBIC_TRAINING_STRESS | string | 是 | 单次运动对身体无氧系统产生的训练刺激等级，刺激等级越高刺激取值越大，取值范围：[0.0, 5.0]。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_HEART_RATE | string | 是 | 心率，单位：bpm。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_DURATION | string | 是 | 运动时间，单位：s。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_TOTAL_CALORIES | string | 是 | 总消耗热量，单位：cal。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_ACTIVE_CALORIE | string | 是 | 活动热量，单位：cal。 支持羽毛球、爬楼、网球、匹克球、足球。 |
| REALTIME_KEY_AVG_SHOT_SPEED | string | 是 | 平均拍速，单位：km/h。 支持羽毛球。 |
| REALTIME_KEY_SHOTS | string | 是 | 挥拍次数。 支持羽毛球。 |
| REALTIME_KEY_MAX_CONTINUOUS_RALLY | string | 是 | 最长连续对打回合数。 支持羽毛球、网球、匹克球。 |
| REALTIME_KEY_FOREHAND_STROKE | string | 是 | 正手击球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_BACKHAND_STROKE | string | 是 | 反手击球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_SMASH | string | 是 | 杀球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_HIGH_CLEAR | string | 是 | 高远球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_MAX_SHOT_SPEED | string | 是 | 最大拍速，单位：km/h。 支持羽毛球。 |
| REALTIME_KEY_OVERHAND_STROKE | string | 是 | 上手击球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_UNDERHAND_STROKE | string | 是 | 下手击球次数，单位：次。 支持羽毛球。 |
| REALTIME_KEY_TOTAL_STEPS | string | 是 | 运动步数，单位：步。 支持爬楼。 |
| REALTIME_KEY_FLOORS | string | 是 | 楼层数。 支持爬楼。 |
| REALTIME_KEY_AVG_FLOOR_SPEED | string | 是 | 爬楼速度，单位：层/分钟。 支持爬楼。 |
| REALTIME_KEY_FOREHAND | string | 是 | 正手击球次数，单位：次。 支持网球、匹克球。 |
| REALTIME_KEY_BACKHAND | string | 是 | 反手击球次数，单位：次。 支持网球、匹克球。 |
| REALTIME_KEY_SWING_TIMES | string | 是 | 挥拍次数，单位：次。 支持网球、匹克球。 |
| REALTIME_KEY_GOALS_TIMES | string | 是 | 进球次数，单位：次。 支持足球。 |
| REALTIME_KEY_ASSISTS_TIMES | string | 是 | 助攻次数。 支持足球。 |
| REALTIME_KEY_SUNRISE_TIME_HOUR | string | 是 | 日出时间，单位：h。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SUNRISE_TIME_MIN | string | 是 | 日出时间，单位：min。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SUNSET_TIME_HOUR | string | 是 | 日落时间，单位：h。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SUNSET_TIME_MIN | string | 是 | 日落时间，单位：min。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_DISTANCE | string | 是 | 滑雪滑行距离，单位：km。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_DISTANCE | string | 是 | 运动距离，单位：m。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_MAX_SPEED | string | 是 | 滑雪最大速度，单位：km/h。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVERAGE_SPEED | string | 是 | 滑雪平均速度，单位：km/h。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_VERTICAL_SPEED | string | 是 | 滑雪垂直速度，单位：km/h。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKI_TRIP_TIMES | string | 是 | 滑雪趟数。 |
| REALTIME_KEY_SKIING_MAX_SLOPE_DEGREE | string | 是 | 滑雪最大坡度，单位：°。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVG_SLOPE_DEGREE | string | 是 | 滑雪平均坡度，单位：°。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TOTAL_TURN_NUMBER | string | 是 | 滑雪转弯次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TOTAL_MID_LONG_TURN | string | 是 | 滑雪中长转弯次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TOTAL_SHORT_LONG_TURN | string | 是 | 滑雪短转弯次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TOTAL_AVG_TURN_FREQ | string | 是 | 滑雪平均转弯频率,单位：次/min。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_MAX_GFORCE | string | 是 | 滑雪最大G-force，即滑雪者滑行或过弯时身体承受的最大惯性力。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVG_GFORCE | string | 是 | 滑雪平均G-force，即滑雪者滑行或过弯时身体承受的平均惯性力。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_TOTAL_ALTITUDE | string | 是 | 当前海拔，单位：m。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_TOTAL_DESCEND | string | 是 | 累计下降的海拔，单位：m。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_TOTAL_RISE | string | 是 | 累计上升的海拔，单位：m。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_LOCATION_LONGITUDE | string | 是 | 所在位置的经度，单位：°。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_LOCATION_LATITUDE | string | 是 | 所在位置的纬度，单位：°。 支持滑雪。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_FALLS | string | 是 | 滑雪摔倒次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_SKIDDING | string | 是 | 滑雪搓雪次数。 |
| REALTIME_KEY_SKIING_SKIDDING_RATIO | string | 是 | 滑雪搓雪占比，单位：%。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_STEERING | string | 是 | 滑雪走刃次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_STEERING_RATIO | string | 是 | 滑雪走刃占比，单位：%。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_CARVING | string | 是 | 滑雪卡宾次数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_CARVING_RATIO | string | 是 | 滑雪卡宾占比，单位：%。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TURN_ROUNDNESS | string | 是 | 滑雪弯形圆润度。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_TURN_SYMMETRY | string | 是 | 滑雪弯形对称度。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVERAGE_PARALLELISM | string | 是 | 滑雪平均平行率。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVERAGE_EDGING_SYNC | string | 是 | 滑雪平均立刃同步率。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_AVERAGE_EDGE_ANGLE | string | 是 | 滑雪平均立刃角度，单位：°。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_MAX_EDGE_ANGLE | string | 是 | 滑雪最大立刃角度，单位：°。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_EARLY_MOVEMENT_INDEX | string | 是 | 滑雪提前移动指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_EARLY_WEIGHT_TRANSFER | string | 是 | 滑雪提前重心变化指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_EARLY_EDGING | string | 是 | 滑雪提前立刃指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_PROGRESSIVE_EDGING | string | 是 | 滑雪渐进式立刃指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_OUTSIDE_SKI_PRESSURE_INDEX | string | 是 | 滑雪外侧压感指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SKIING_PRESSURE_SMOOTHNESS_INDEX | string | 是 | 滑雪压力平滑指数。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SERVE | string | 是 | 发球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SWING_SPEED | string | 是 | 挥拍速度，单位：km/h。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BANDEJA | string | 是 | 班德哈次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_VIBORA | string | 是 | 维博拉次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_SHOT | string | 是 | 正手击球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_SMASH | string | 是 | 正手高压球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_DROP | string | 是 | 正手吊小球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_BAJADA | string | 是 | 正手巴哈达次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_DRIVE | string | 是 | 正手抽球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_BACKSPIN | string | 是 | 正手下旋球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_FOREHAND_VOLLEY | string | 是 | 正手截击次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_SHOT | string | 是 | 反手击球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_SMASH | string | 是 | 反手高压球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_BAJADA | string | 是 | 反手巴哈达次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_DROP | string | 是 | 反手吊小球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_DRIVE | string | 是 | 反手抽球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_BACKSPIN | string | 是 | 反手下旋球次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_BACKHAND_VOLLEY | string | 是 | 反手截击次数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_MOVEMENT_DISTANCE | string | 是 | 运动过程中的移动距离，单位：m。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_SETS_WON | string | 是 | 获胜局数。 支持笼式网球。 **起始版本：** 26.0.1。 |
| REALTIME_KEY_TOTAL_SETS | string | 是 | 总局数。 支持笼式网球。 **起始版本：** 26.0.1。 |
