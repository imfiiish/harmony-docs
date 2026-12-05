---
title: "Soccer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-soccer
fileName: health-litewearable-soccer
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps > Open Data Types > Workout Record Data"
updated: "2026-12-02 11:49:41"
---
# Soccer

This type of data is open starting from API version 6.1.1(24).

The following table lists the types of soccer records.

| **Subtype Constant** | **Description** | Data Source |
| --- | --- | --- |
| [exerciseSequenceHelper.soccer.EXERCISE_TYPE](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#constant-4) | Soccer. | Lite wearables (sports watches) |

#### Associated Statistical Data

Field definition: [exerciseSequenceHelper.soccer.SummaryFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#summaryfields-3)

| **Field** | Description | Type | Mandatory |
| --- | --- | --- | --- |
| startTime | Workout start time, which is a Unix timestamp in milliseconds. | number | Yes |
| totalTime | Total workout duration, in seconds. | number | Yes |
| targetDuration | Target workout duration, in seconds. The default value is **0**. | number | No |
| avgHeartRate | Average heart rate during the entire workout, in bpm. The default value is **0**. | number | No |
| maxHeartRate | Maximum heart rate during the workout, in bpm. The default value is **0**. | number | No |
| mHeartrateZoneType | Heart rate zone type. The value **0** indicates the maximum heart rate zone, and the value **1** indicates the heart rate reserve zone. The default value is **0**. | number | No |
| startHeartRate | Heart rate when heart rate recovery measurement starts, in bpm. The default value is **0**. | number | No |
| endHeartRate | Heart rate when heart rate recovery measurement ends, in bpm. The default value is **0**. | number | No |
| loadPeakLevel | Peak level of the workout load. A higher level indicates a better workout effect. The default value is **0**. | number | No |
| aerobicTrainingStress | Aerobic training stress, which quantifies the aerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. | number | No |
| anaerobicTrainingStress | Anaerobic training stress, which quantifies the anaerobic workout load. The value range is [0.0, 5.0]. The default value is **0**. | number | No |
| recoveryTime | Estimated recovery time, in hours. The default value is **0**. | number | No |
| totalCalories | Total calories burned during the workout, including basal metabolic calories and active calories. Unit: cal. Value range: (0, ∞). | number | Yes |
| activeCalorie | Active calories burned during the workout, excluding basal metabolic calories. Unit: cal. Value range: (0, ∞). | number | Yes |
| goalsTimes | Number of goals. Value range: [0, 10000]. The default value is **0**. | number | No |
| assistsTimes | Number of assists. Value range: [0, 10000]. The default value is **0**. | number | No |
| savesTimes | Number of saves. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| jumpTimes | Number of jumps. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| sprintTimes | Number of sprints. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| turnSpeedUpTimes | Number of turn accelerations. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| swerveSpeedUpTimes | Number of direction-of-change accelerations. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| playerPosition | Player position. Value range: [0, 100]. The default value is **0**. **0**: left forward; **1**: right forward; **2**: center forward; **3**: defender; **4**: attacking midfielder; **5**: goalkeeper; **6**: ball kid; **7**: midfielder; **8**: center-back; **9**: defensive midfielder; **10**: left-back; **11**: left wing-back; **12**: left midfielder; **13**: left winger; **14**: photographer; **15**: referee; **16**: right-back; **17**: right wing-back; **18**: right midfielder; **19**: right winger; **20**: shadow striker; **21**: substitute player; **22**: sweeper. **Since:** 26.0.1 | number | No |
| maxJumpHeight | Maximum jump height, in cm. The default value is **0**. **Since:** 26.0.1 | number | No |
| maxAcceleration | Maximum acceleration. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |
| goalConceded | Number of goals conceded. Value range: [0, 10000]. The default value is **0**. **Since:** 26.0.1 | number | No |

#### Associated Detailed Data

Field definition: [exerciseSequenceHelper.soccer.DetailFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-exercisesequencehelper-lite#detailfields-3)

| **Field** | Description | **Type** | Mandatory |
| --- | --- | --- | --- |
| exerciseHeartRate | Workout heart rate details. | [ExerciseHeartRate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthfields-lite#exerciseheartrate)[] | No |
