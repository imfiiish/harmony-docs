---
title: "Managing Real-Time Workout Data"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-realtime-manage
fileName: health-litewearable-realtime-manage
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps"
updated: "2026-12-02 11:49:35"
---
# Managing Real-Time Workout Data

Real-time workout data refers to the dynamic data that is continuously collected by the wearable and reported in real time at a certain frequency during a workout.

This section describes all dynamic data that can be displayed on the wearable during a workout, as well as the capabilities of subscribing to and writing dynamic data.

Starting from API version 6.1.1(24), stair climbing, badminton, pickleball, strength training, soccer, and tennis are supported.

Starting from API version 26.0.1, outdoor cycling, outdoor running, skiing, padel, pilates, and free training are supported.

#### Workout Types

#### Padel

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| avgShotSpeed | number | No | Average swing speed. |
| backhand | number | No | Number of backhand shots. |
| backhandBackspin | number | No | Number of backhand slice shots. |
| backhandBajada | number | No | Number of backhand bajadas. |
| backhandDrive | number | No | Number of backhand drives. |
| backhandDrop | number | No | Number of backhand drop shots. |
| backhandSmash | number | No | Number of backhand smashes. |
| backhandVolley | number | No | Number of backhand volleys. |
| bandeja | number | No | Number of bandejas. |
| forehand | number | No | Number of forehand shots. |
| forehandBackspin | number | No | Number of forehand slice shots. |
| forehandBajada | number | No | Number of forehand bajadas. |
| forehandDrive | number | No | Number of forehand drives. |
| forehandDrop | number | No | Number of forehand drop shots. |
| forehandSmash | number | No | Number of forehand smashes. |
| forehandVolley | number | No | Number of forehand volleys. |
| maxContinuousRally | number | No | Longest rally. |
| maxShotSpeed | number | No | Maximum swing speed. |
| movementDistance | number | No | Distance moved. Unit: meters. |
| serve | number | No | Number of serves. |
| swingTimes | number | No | Number of swings. |
| vibora | number | No | Number of viboras. |

#### Strength Training

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |

#### Free Training

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |

#### Pilates

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |

#### Outdoor Skiing

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| averageEdgeAngle | number | No | Average edge angle. Unit: degrees (°). |
| averageEdgingSync | number | No | Average edge angle synchronization rate. |
| averageParallelism | number | No | Average parallelism rate. |
| averageSpeed | number | Yes | Average speed. Unit: m/s. |
| avgGForce | number | Yes | Average g-force. |
| avgTurnFreq | number | Yes | Average turn frequency. Unit: turns/minute. |
| carving | number | No | Number of carving turns. |
| carvingRatio | number | No | Carving ratio. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| earlyEdging | number | No | Percentage of turn cycle spent in early edging. |
| earlyMovementIndex | number | No | Early movement index. |
| earlyWeightTransfer | number | No | Early weight transfer. |
| falls | number | No | Number of falls. |
| latitude | number | Yes | Latitude. Unit: degrees. |
| leftTurnCount | number | Yes | Number of left turns. |
| longitude | number | Yes | Longitude. Unit: degrees. |
| maxEdgeAngle | number | No | Maximum edge angle. Unit: degrees (°). |
| maxGForce | number | Yes | Maximum g-force. |
| maxSpeed | number | Yes | Maximum speed. Unit: m/s. |
| midLongTurn | number | Yes | Number of medium-to-long turns. |
| outsideSkiPressureIndex | number | No | Outside edge pressure index. Unit: kg. |
| pressureSmoothnessIndex | number | No | Pressure smoothness index. |
| progressiveEdging | number | No | Progressive edging. Unit: °/s. |
| rightTurnCount | number | Yes | Number of right turns. |
| shortRadiusTurn | number | Yes | Number of short turns. |
| skiAvgSlopeDegree | number | Yes | Average slope angle. Unit: degrees (°). |
| skidding | number | No | Number of skidded turns. |
| skiddingRatio | number | No | Skidding ratio. |
| skiingCount | number | Yes | Number of runs. |
| skiingDistance | number | Yes | Distance skied. Unit: meters. |
| skiingMaxSlope | number | Yes | Maximum slope angle. |
| skiingTime | number | Yes | Skiing duration. Unit: ms. |
| steering | number | No | Number of edging turns. |
| steeringRatio | number | No | Edging ratio. |
| totalAltitude | number | Yes | Total ascent. Unit: meters. |
| totalAvgTurnFreq | number | Yes | Overall average turn frequency. Unit: turns/minute. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| totalMidLongTurn | number | Yes | Total number of medium-to-long turns. |
| totalShortRadiusTurn | number | Yes | Total number of short turns. |
| totalTurnNumber | number | Yes | Total number of turns. |
| turnNumber | number | Yes | Number of turns. |
| turnRoundness | number | No | Turn roundedness. |
| turnSymmetry | number | No | Turn symmetry. |

#### Indoor Skiing

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| averageEdgeAngle | number | No | Average edge angle. Unit: degrees (°). |
| averageEdgingSync | number | No | Average edge angle synchronization rate. |
| averageParallelism | number | No | Average parallelism rate. |
| averageSpeed | number | Yes | Average speed. Unit: m/s. |
| avgTurnFreq | number | Yes | Average turn frequency. Unit: turns/minute. |
| carving | number | No | Number of carving turns. |
| carvingRatio | number | No | Carving ratio. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| earlyEdging | number | No | Percentage of turn cycle spent in early edging. |
| earlyMovementIndex | number | No | Early movement index. |
| earlyWeightTransfer | number | No | Early weight transfer. |
| falls | number | No | Number of falls. |
| leftTurnCount | number | Yes | Number of left turns. |
| maxEdgeAngle | number | No | Maximum edge angle. Unit: degrees (°). |
| maxSpeed | number | Yes | Maximum speed. Unit: m/s. |
| outsideSkiPressureIndex | number | No | Outside edge pressure index. Unit: kg. |
| pressureSmoothnessIndex | number | No | Pressure smoothness index. |
| progressiveEdging | number | No | Progressive edging. Unit: °/s. |
| rightTurnCount | number | Yes | Number of right turns. |
| skiAvgSlopeDegree | number | Yes | Average slope angle. Unit: degrees (°). |
| skidding | number | No | Number of skidded turns. |
| skiddingRatio | number | No | Skidding ratio. |
| skiingCount | number | Yes | Number of runs. |
| skiingDistance | number | Yes | Distance skied. Unit: meters. |
| skiingMaxSlope | number | Yes | Maximum slope angle. |
| skiingTime | number | Yes | Skiing duration. Unit: ms. |
| steering | number | No | Number of edging turns. |
| steeringRatio | number | No | Edging ratio. |
| totalAvgTurnFreq | number | Yes | Overall average turn frequency. Unit: turns/minute. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| totalTurnNumber | number | Yes | Total number of turns. |
| turnNumber | number | Yes | Number of turns. |
| turnRoundness | number | No | Turn roundedness. |
| turnSymmetry | number | No | Turn symmetry. |

#### Cross-Country Skiing

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| averageEdgeAngle | number | No | Average edge angle. Unit: degrees (°). |
| averageEdgingSync | number | No | Average edge angle synchronization rate. |
| averageParallelism | number | No | Average parallelism rate. |
| averageSpeed | number | Yes | Average speed. Unit: m/s. |
| carving | number | No | Number of carving turns. |
| carvingRatio | number | No | Carving ratio. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| earlyEdging | number | No | Percentage of turn cycle spent in early edging. |
| earlyMovementIndex | number | No | Early movement index. |
| earlyWeightTransfer | number | No | Early weight transfer. |
| falls | number | No | Number of falls. |
| latitude | number | Yes | Latitude. Unit: degrees. |
| longitude | number | Yes | Longitude. Unit: degrees. |
| maxEdgeAngle | number | No | Maximum edge angle. Unit: degrees (°). |
| outsideSkiPressureIndex | number | No | Outside edge pressure index. Unit: kg. |
| pressureSmoothnessIndex | number | No | Pressure smoothness index. |
| progressiveEdging | number | No | Progressive edging. Unit: °/s. |
| skidding | number | No | Number of skidded turns. |
| skiddingRatio | number | No | Skidding ratio. |
| steering | number | No | Number of edging turns. |
| steeringRatio | number | No | Edging ratio. |
| totalAltitude | number | Yes | Total ascent. Unit: meters. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| totalRise | number | Yes | Total ascent. Unit: meters. |
| turnRoundness | number | No | Turn roundedness. |
| turnSymmetry | number | No | Turn symmetry. |

#### Ski Mountaineering

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| skiingTime | number | Yes | Skiing duration. Unit: ms. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| skiingDistance | number | Yes | Distance skied. Unit: meters. |
| maxSpeed | number | Yes | Maximum speed. Unit: m/s. |
| averageSpeed | number | Yes | Average speed. Unit: m/s. |
| skiingCount | number | Yes | Number of runs. |
| skiingMaxSlope | number | Yes | Maximum slope angle. |
| skiAvgSlopeDegree | number | Yes | Average slope angle. Unit: degrees (°). |
| turnNumber | number | Yes | Number of turns. |
| totalTurnNumber | number | Yes | Total number of turns. |
| midLongTurn | number | Yes | Number of medium-to-long turns. |
| totalMidLongTurn | number | Yes | Total number of medium-to-long turns. |
| shortRadiusTurn | number | Yes | Number of short turns. |
| totalShortRadiusTurn | number | Yes | Total number of short turns. |
| avgTurnFreq | number | Yes | Average turn frequency. Unit: turns/minute. |
| totalAvgTurnFreq | number | Yes | Overall average turn frequency. Unit: turns/minute. |
| avgGForce | number | Yes | Average g-force. |
| totalAltitude | number | Yes | Total ascent. Unit: meters. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| longitude | number | Yes | Longitude. Unit: degrees. |
| latitude | number | Yes | Latitude. Unit: degrees. |
| leftTurnCount | number | Yes | Number of left turns. |
| rightTurnCount | number | Yes | Number of right turns. |
| maxGForce | number | Yes | Maximum g-force. |
| falls | number | No | Number of falls. |
| skidding | number | No | Number of skidded turns. |
| skiddingRatio | number | No | Skidding ratio. |
| steering | number | No | Number of edging turns. |
| steeringRatio | number | No | Edging ratio. |
| carving | number | No | Number of carving turns. |
| carvingRatio | number | No | Carving ratio. |
| turnRoundness | number | No | Turn roundedness. |
| turnSymmetry | number | No | Turn symmetry. |
| averageParallelism | number | No | Average parallelism rate. |
| averageEdgingSync | number | No | Average edge angle synchronization rate. |
| averageEdgeAngle | number | No | Average edge angle. Unit: degrees (°). |
| maxEdgeAngle | number | No | Maximum edge angle. Unit: degrees (°). |
| earlyMovementIndex | number | No | Early movement index. |
| earlyWeightTransfer | number | No | Early weight transfer. |
| earlyEdging | number | No | Percentage of turn cycle spent in early edging. |
| progressiveEdging | number | No | Progressive edging. Unit: °/s. |
| outsideSkiPressureIndex | number | No | Outside edge pressure index. Unit: kg. |
| pressureSmoothnessIndex | number | No | Pressure smoothness index. |

#### Outdoor Running

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| GCTimeBalance | number | Yes | Left-right ground contact balance. Unit: %. |
| analogPower | number | Yes | Virtual power statistics. |
| averagePace | number | Yes | Average pace. Unit: s/km. |
| cadence | number | Yes | Cadence. Unit: steps/minute. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| groundContactTime | number | Yes | Ground contact time. Unit: ms. |
| latitude | number | Yes | Latitude. Unit: degrees. |
| longitude | number | Yes | Longitude. Unit: degrees. |
| pace | number | Yes | Pace. Unit: s/km. |
| realAvgAnalogPower | number | Yes | Average actual virtual power. |
| step | number | Yes | Step count. |
| totalAltitude | number | Yes | Total ascent. Unit: meters. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| totalRise | number | Yes | Total ascent. Unit: meters. |
| verticalOscillation | number | Yes | Vertical oscillation. Unit: cm. |

#### Outdoor Cycling

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| analogCadence | number | Yes | Virtual cadence. Unit: revolutions/minute. |
| analogPower | number | Yes | Virtual power statistics. |
| averageSpeed | number | Yes | Average speed. Unit: m/s. |
| avgAnalogCadence | number | Yes | Average virtual cadence. Unit: revolutions/minute. |
| distance | number | Yes | Distance statistics. Unit: meters. |
| inclination | number | Yes | Slope. Unit: %. |
| latitude | number | Yes | Latitude. Unit: degrees. |
| longitude | number | Yes | Longitude. Unit: degrees. |
| maxSpeed | number | Yes | Maximum speed. Unit: m/s. |
| realAvgAnalogPower | number | Yes | Average actual virtual power. |
| speed | number | Yes | Speed details. Unit: m/s. |
| totalAltitude | number | Yes | Total ascent. Unit: meters. |
| totalDescend | number | Yes | Total descent. Unit: meters. |
| totalRise | number | Yes | Total ascent. Unit: meters. |

#### Pickleball

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| forehandDink | number | No | Number of forehand dinks. |
| forehandBackspin | number | No | Number of forehand slices. |
| forehandVolley | number | No | Number of forehand volleys. |
| forehandDrive | number | No | Number of forehand drives. |
| backhandDink | number | No | Number of backhand dinks. |
| backhandBackspin | number | No | Number of backhand slices. |
| backhandVolley | number | No | Number of backhand volleys. |
| backhandDrive | number | No | Number of backhand drives. |
| swingSpeed | number | No | Swing speed. Unit: km/h. |
| swingTimes | number | No | Total number of swings (including all forehand serves, forehand shots, and backhand shots). |
| maxContinuousRally | number | No | Longest rally. |
| forehand | number | No | Total number of forehand shots. |
| backhand | number | No | Total number of backhand shots. |
| avgShotSpeed | number | No | Average swing speed. Unit: km/h. |
| maxShotSpeed | number | No | Maximum swing speed. Unit: km/h. |

#### Soccer

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| jumpTimes | number | No | Number of jumps. |
| sprintTimes | number | No | Number of sprints. |
| turnSpeedUpTimes | number | No | Number of turn accelerations. |
| swerveSpeedUpTimes | number | No | Number of direction-of-change accelerations. |
| playerPosition | number | No | Player position. **0**: left forward; **1**: right forward; **2**: center forward; **3**: defender; **4**: attacking midfielder; **5**: goalkeeper; **6**: ball kid; **7**: midfielder; **8**: center-back; **9**: defensive midfielder; **10**: left-back; **11**: left wing-back; **12**: left midfielder; **13**: left winger; **14**: photographer; **15**: referee; **16**: right-back; **17**: right wing-back; **18**: right midfielder; **19**: right winger; **20**: shadow striker; **21**: substitute player; **22**: sweeper. |
| goalsTimes | number | No | Number of goals. |
| assistsTimes | number | No | Number of assists. |
| savesTimes | number | No | Number of saves. |
| maxJumpHeight | number | No | Maximum jump height. Unit: cm. |
| maxAcceleration | number | No | Maximum acceleration. |
| goalConceded | number | No | Number of goals conceded. |

#### Badminton

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| avgShotSpeed | number | No | Average shot speed. Unit: km/h. |
| maxShotSpeed | number | No | Maximum shot speed. Unit: km/h. |
| shots | number | No | Total number of shots. |
| maxContinuousRally | number | No | Longest rally. |
| forehandStroke | number | No | Number of forehand shots. |
| backhandStroke | number | No | Number of backhand shots. |
| overhandStroke | number | No | Number of overhead shots, such as serves and smashes. |
| underhandStroke | number | No | Number of underhand shots, such as lifts and drops. |
| smash | number | No | Number of smashes. |
| highClear | number | No | Number of clears. |

#### Tennis

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| serve | number | No | Number of serves. |
| forehand | number | No | Total number of forehand shots. |
| forehandTopspin | number | No | Number of forehand topspin shots. |
| forehandFlat | number | No | Number of forehand flat shots. |
| forehandBackspin | number | No | Number of forehand slices. |
| forehandVolley | number | No | Number of forehand volleys. |
| backhand | number | No | Total number of backhand shots. |
| backhandTopspin | number | No | Number of backhand topspin shots. |
| backhandBackspin | number | No | Number of backhand slices. |
| backhandVolley | number | No | Number of backhand volleys. |
| swingTimes | number | No | Total number of swings (including all forehand serves, forehand shots, and backhand shots). |
| maxContinuousRally | number | No | Longest rally. |
| forehandSmash | number | No | Number of forehand smashes. |
| backhandSmash | number | No | Number of backhand smashes. |
| avgShotSpeed | number | No | Average swing speed. Unit: km/h. |
| maxShotSpeed | number | No | Maximum swing speed. Unit: km/h. |

#### Stair Climbing

| **Name** | **Type** | Read-Only | **Description** |
| --- | --- | --- | --- |
| activeCalorie | number | Yes | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). |
| activeTime | number | Yes | Active duration. Unit: seconds. |
| aerobicTrainingStress | number | Yes | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| anaerobicTrainingStress | number | Yes | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. |
| duration | number | Yes | Workout duration. Unit: seconds. |
| heartRate | number | Yes | Workout heart rate. Unit: beats/minute. |
| totalCalories | number | Yes | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). |
| totalRise | number | Yes | Total ascent. Unit: meters. |
| floors | number | No | Floors climbed. |
| avgFloorSpeed | number | No | Average floors climbed per minute. |
| stairs | number | No | Steps climbed. |
| totalSteps | number | No | Total step count. |

#### Subscribing to/Writing Real-Time Workout Data

After a workout is started, you can call [onData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#ondata) to subscribe to real-time data generated during the workout and call [sendData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#ondata) to write real-time data. For details, please refer to [Managing Workouts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-sport-linkage-manage).
