---
title: "Managing Workouts"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-sport-linkage-manage
fileName: health-litewearable-sport-linkage-manage
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Lite Wearable Apps"
updated: "2026-12-02 11:49:37"
---
# Managing Workouts

#### Use Cases

Starting from version 6.1.1(24), workout management is supported.

Workout management includes configuring, starting, pausing, resuming, and stopping a workout. It also covers data subscription and unsubscription, the delivery of fused data, and read/write operations for workout records.

#### API Description

| API | Description |
| --- | --- |
| [config](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#config)(workoutConfig: WorkoutConfig): void | Configures a workout. |
| [start](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#start)(): StartResult | Starts a workout. |
| [pause](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#pause)(): void | Pauses a workout. |
| [resume](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#resume)(): void | Resumes a workout. |
| [stop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#stop)(): void | Stops a workout. |
| [onData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#ondata)(dataType: undefined, listener: Callback<[SampleReal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | Subscribes to all types of data. |
| [offData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#offdata)(dataType: undefined, listener?: Callback<[SampleReal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | Unsubscribes from all types of data. |
| [sendData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#senddata)(sampleReal: [SampleReal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]): void | Delivers fused workout data. |
| [readData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstorereaddata)<T extends ExerciseSequence>(request: exercisesequencereadrequest, callback: Callback<T[]>): void | Reads the latest workout record. |
| [saveData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/health-api-healthstore-lite#healthstoresavedata)(exerciseSequence: ExerciseSequence): void | Saves workout records. |

#### Before Getting Started

- [Apply for Health Service Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-apply).
- Call the [user authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-add-permissions) API to guide the user to grant the required permissions. According to the [data permission overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-litewearable-permission-description), the user needs to enable the workout record read and write permissions, as well as the workout API control permission.
- Refer to [Health Service Kit FAQs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-faqs) if needed.

#### Development Procedure

1. Import the Health Service Kit functional module.
  ```
  import healthService from '@hms.health.service';
  import healthStore from '@hms.health.store';
  ```
2. Configure a workout.
  ```
  function config() {
    let workoutOptions = {
      linkageType: healthService.workout.LinkageType.ACTIVITY_LINK,
      sportType: healthStore.exerciseSequenceHelper.badminton.EXERCISE_TYPE.id,
      activityGoals: [
        {
          type: healthService.workout.TargetType.CALORIE,
          value: 100
        }
      ]
    };
    try {
      healthService.workout.config(workoutOptions);
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
3. Start the workout.
  ```
  function start() {
    try {
      let startResult = healthService.workout.start();
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
4. Pause/Resume the workout.
  ```
  function pause() { // Pause the workout.
    try {
      healthService.workout.pause();
    } catch (err) {
      // Handle the exception.
    }
  }
  
  function resume() { // Resume the workout.
    try {
      healthService.workout.resume();
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
5. Subscribe to data to obtain workout data in real time, and process the obtained workout data.
  ```
  function onData() {
    const callback = (sampleReals) => {
      // Processing logic for workout data callback.
    };
  
    try {
      healthService.workout.onData(undefined, callback);
    } catch (e) {
      if (e.code === 1009104001) { // Another app has called the start API to start the workout linkage.
        // Go back to the preparation screen.
      } else if (e.code === 1009104003) { // The command is invalid in the current state. Start the workout first.
        // Go back to the preparation screen.
      }
    }
  }
  ```
6. Deliver fused data. Call the API at the appropriate time depending on your need.
  ```
  function sendData() {
    let sampleReal = {
      dataType: healthStore.healthDataTypes.WORKOUT_REALTIME,
      time: new Date().getTime(),
      fields: {
        avgShotSpeed: 10
      }
    };
  
    try {
      healthService.workout.sendData([sampleReal]);
    } catch(err) {
     // Handle the exception.
    }
  }
  ```
7. Unsubscribe from data. Call the API at the appropriate time depending on your need.
  ```
  function offData() {
    const callback = (sampleReals) => {
      // Processing logic for workout data callback.
    };
  
    try {
      healthService.workout.offData(undefined, callback);
    } catch (e) {
      // Handle the exception.
    }
  }
  ```
8. Save workout records.
  ```
  function saveData() {
    let healthSequence = {
      dataType: healthStore.healthDataTypes.WORKOUT_REALTIME,
      // DataSourceId returned by the insertDataSource API.
      dataSourceId: 'xxx',
      localDate: '09/26/2023',
      startTime: 1695740400000,  // 2023-9-26 23:00:00
      endTime: 1695769200000,   // 2023-9-27 7:00:00
      timeZone: '+0800',
      modifiedTime: 1695769200000,
      exerciseType: healthStore.exerciseSequenceHelper.badminton.EXERCISE_TYPE,
      duration: 1800000,
      summaries: {
        avgShotSpeed: 25.5,
        maxShotSpeed: 32.8,
        shots: 125,
        maxContinuousRally: 7,
        forehandStroke: 45,
        backhandStroke: 32,
        overhandStroke: 18,
        underhandStroke: 10,
        smash: 23,
        highClear: 15
      }
    }
  
    try {
      healthStore.saveData(healthSequence);
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
9. Read workout records.
  ```
  function readData() {
    const startTime = 1698040800000; // 2023-10-23 14:00:00
    const endTime = 1698042600000; // 2023-10-23 14:30:00
  
    const sequenceReadRequest = {
      startTime: startTime,
      endTime: endTime,
      exerciseType: healthStore.exerciseSequenceHelper.badminton.EXERCISE_TYPE,
      count: 1,
      sortOrder: healthStore.SortOrder.DESC,
      readOptions: {
        withPartialDetails: ['exerciseHeartRate']
      }
    };
  
    const callback = (samplePoints) => {
      // Processing logic for record data callback.
    };
  
    try {
      healthStore.readData(sequenceReadRequest, callback);
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
10. Stop the workout.
  ```
  function stop() {
    try {
      healthService.workout.stop();
    } catch (err) {
      // Handle the exception.
    }
  }
  ```
