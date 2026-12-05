---
title: "workout_dict_data.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-workout-dict-data-h
fileName: capi-workout-dict-data-h
lang: en
section: "Guides and API references > API references > Application Services > Health Service Kit > C APIs > Header Files"
updated: "2026-12-02 11:55:08"
---
# workout_dict_data.h

#### Overview

Provides the capability for apps to exchange workout data with wearables, such as transmitting workout data like heart rate and calories burned in real time.

**File to include:** <HealthServiceKit/workout_dict_data.h>

**Library:** libworkout_dict_data_ndk.so

**System capability:** SystemCapability.Health.HealthService.Lite

**Since:** 26.0.1

**Related module:** [Workout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-workout)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [int32_t HMS_Workout_GetDictData(char* userBuffer, uint32_t userBufferSize, uint32_t *actualSize)](#hms_workout_getdictdata) | Obtains the user's workout data recorded by the wearable, such as heart rate and calories burned. |
| [int32_t HMS_Workout_SetDictData(const char *userBuffer, uint32_t userBufferSize)](#hms_workout_setdictdata) | Provides data generated after algorithm processing to the wearable. |

#### Function Description

#### HMS_Workout_GetDictData()

```
int32_t HMS_Workout_GetDictData(char* userBuffer, uint32_t userBufferSize, uint32_t *actualSize)
```

**Description**

Obtains the user's workout data recorded by the wearable, such as heart rate and calories burned.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| char* userBuffer | Cache of the workout data field. As an output parameter, this parameter cannot be empty. The output is in JSON format, and the string is encoded using UTF-8. Currently, only badminton, tennis, pickleball, and Padel are supported. The field content is as follows: Badminton: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"activeTime": 100,"aerobicTrainingStress": 3,"anaerobicTrainingStress": 3,"heartRate": 80,"duration": 100,"totalCalories": 100,"activeCalorie": 50,"avgShotSpeed": 50,"maxShotSpeed": 198,"shots": 1500,"maxContinuousRally": 421,"forehandStroke": 700,"backhandStroke": 600,"overhandStroke": 700,"underhandStroke": 300,"smash": 100,"highClear": 100}}] Tennis: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"activeTime": 100,"aerobicTrainingStress": 3,"anaerobicTrainingStress": 3,"heartRate": 80,"duration": 100,"totalCalories": 100,"activeCalorie": 50,"forehand": 200,"backhand": 300,"swingTimes": 400,"maxContinuousRally": 500}}] Pickleball: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"activeTime": 100,"aerobicTrainingStress": 3,"anaerobicTrainingStress": 3,"heartRate": 80,"duration": 100,"totalCalories": 100,"activeCalorie": 50,"forehand": 200,"backhand": 300,"swingTimes": 400,"maxContinuousRally": 500}}] Padel: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"activeTime": 100,"aerobicTrainingStress": 3,"anaerobicTrainingStress": 3,"heartRate": 80,"duration": 100,"totalCalories": 100,"activeCalorie": 50,"serve": 50,"avgShotSpeed": 80,"maxShotSpeed": 100,"forehand": 100,"bandeja": 100,"vibora": 100,"forehandSmash": 100,"forehandDrop": 100,"forehandBajada": 100,"forehandDrive": 100,"forehandBackspin": 80,"forehandVolley": 100,"backhand": 100,"backhandSmash": 100,"backhandBajada": 100,"backhandDrop": 100,"backhandDrive": 100,"backhandBackspin": 100,"backhandVolley": 100,"swingTimes": 100,"maxContinuousRally": 100,"movementDistance": 100,"setsWon": 3,"totalSets": 5}}] |
| uint32_t userBufferSize | Cache length of the workout data field, including the null character at the end. As an input parameter, the value range is (0, actualSize]. |
| uint32_t *actualSize | Actual length of the workout data field, including the null character at the end. As an output parameter, this parameter cannot be empty. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | If the operation is successful, **0** is returned. If the operation fails, **401** is returned. The failure causes include: the user buffer is empty, the user buffer size is 0 or the buffer length is less than the required length, or the actual size is empty. |

#### HMS_Workout_SetDictData()

```
int32_t HMS_Workout_SetDictData(const char *userBuffer, uint32_t userBufferSize)
```

**Description**

Provides data generated after algorithm processing to the wearable.

**Since:** 26.0.1

**Parameters**

| Parameter | Description |
| --- | --- |
| const char *userBuffer | Cache of the workout data field. As an input parameter, this parameter cannot be empty. The input is in JSON format, and the string is encoded using UTF-8. Currently, only badminton, tennis, pickleball, and Padel are supported. The field content is as follows: Badminton: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"avgShotSpeed": 50,"maxShotSpeed": 198,"shots": 1500,"maxContinuousRally": 421,"forehandStroke": 700,"backhandStroke": 600,"overhandStroke": 700,"underhandStroke": 300,"smash": 100,"highClear": 100}}] Tennis: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"forehand": 200,"backhand": 300,"swingTimes": 400,"maxContinuousRally": 500}}] Pickleball: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"forehand": 200,"backhand": 300,"swingTimes": 400,"maxContinuousRally": 500}}] Padel: [{"dataType": { "id": 50004 },"time": 1782869193,"fields": {"serve": 50,"avgShotSpeed": 80,"maxShotSpeed": 100,"forehand": 100,"bandeja": 100,"vibora": 100,"forehandSmash": 100,"forehandDrop": 100,"forehandBajada": 100,"forehandDrive": 100,"forehandBackspin": 80,"forehandVolley": 100,"backhand": 100,"backhandSmash": 100,"backhandBajada": 100,"backhandDrop": 100,"backhandDrive": 100,"backhandBackspin": 100,"backhandVolley": 100,"swingTimes": 100,"maxContinuousRally": 100,"movementDistance": 100,"setsWon": 3,"totalSets": 5}}] |
| uint32_t userBufferSize | Cache length of the workout data field, including the null character at the end. As an input parameter, the value range is (0, 4096]. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | If the operation is successful, **0** is returned. If the operation fails, **401** is returned. The failure causes include: the user buffer is empty, or the user buffer size is 0 or exceeds 4,096 bytes. |
