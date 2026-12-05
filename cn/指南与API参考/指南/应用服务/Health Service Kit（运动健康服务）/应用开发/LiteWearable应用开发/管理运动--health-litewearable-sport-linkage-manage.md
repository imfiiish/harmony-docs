---
title: "管理运动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-sport-linkage-manage
fileName: health-litewearable-sport-linkage-manage
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > LiteWearable应用开发"
updated: "2026-11-30 07:09:21"
---
# 管理运动

#### 场景介绍

从6.1.1(24) 版本开始，支持运动管理。

运动管理包含运动的配置、开启、暂停、恢复、停止，数据订阅、取消订阅和下发融合数据，以及锻炼记录的读写。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [config](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#config)(workoutConfig: WorkoutConfig): void | 运动配置。 |
| [start](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#start)(): StartResult | 开启运动。 |
| [pause](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#pause)(): void | 暂停运动。 |
| [resume](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#resume)(): void | 恢复运动。 |
| [stop](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#stop)(): void | 停止运动。 |
| [onData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#ondata)(dataType: undefined, listener: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | 订阅所有类型的数据。 |
| [offData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#offdata)(dataType: undefined, listener?: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | 取消订阅所有类型的数据。 |
| [sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#senddata)(sampleReal: [SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]): void | 下发融合数据。 |
| [readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#healthstorereaddata)<T extends ExerciseSequence>(request: exercisesequencereadrequest, callback: Callback<T[]>): void | 读取最新一条锻炼记录。 |
| [saveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore-lite#healthstoresavedata)(exerciseSequence: ExerciseSequence): void | 保存锻炼记录。 |

#### 开发前检查

- 完成[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)。
- 需先通过[用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-add-permissions)接口引导用户授权，用户授权应根据[数据权限总览](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-permission-description)中要求来打开锻炼记录读/写和运动接口控制权限。
- 常见问题请参考[Health Service Kit常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-faqs)。

#### 开发步骤

1. 导入运动健康服务功能模块。
  ```
  import healthService from '@hms.health.service'
  import healthStore from '@hms.health.store'
  ```
2. 配置运动。
  ```
  config() {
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
      this.showResult1 = 'config begin'
      try {
          healthService.workout.config(workoutOptions);
          this.showResult1 = 'config success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
3. 开启运动。
  ```
  start() {
      this.clearResults()
      this.showResult1 = 'start begin'
      try {
          const ret = healthService.workout.start()
          this.showResult1 = 'start result: ' + JSON.stringify(ret)
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
4. 暂停/恢复运动。
  暂停运动。
  ```
  pause() { // 暂停运动
      this.showResult1 = 'pause begin'
      try {
          healthService.workout.pause();
          this.showResult1 = 'pause success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
  恢复运动。
  ```
  resume() { // 恢复运动
      this.showResult1 = 'resume begin'
      try {
          healthService.workout.resume();
          this.showResult1 = 'resume success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
5. 订阅数据，可以实时获取运动数据，并对获取的运动数据进行处理。
  ```
  onData() {
      this.showResult1 = 'onData begin'
      const callback = (sampleReals) => {
          this.showResult1 = JSON.stringify(sampleReals)
      };
  
      try {
          healthService.workout.onData(undefined, callback);
          this.showResult1 = 'onData success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
6. 下发融合数据（根据需求调整调用时机）。
  ```
  sendData() {
      this.showResult1 = 'sendData begin'
      let sampleReal = {
          dataType: healthStore.healthDataTypes.WORKOUT_REALTIME,
          time: new Date().getTime(),
          fields: {
              avgShotSpeed: 10
          }
      };
  
      try {
          healthService.workout.sendData([sampleReal]);
          this.showResult1 = 'sendData success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
7. 解订阅数据（根据需求调整调用时机）。
  ```
  offData() {
      this.showResult1 = 'offData begin'
      const callback = (sampleReals) => {
          this.showResult1 = JSON.stringify(sampleReals)
      };
  
      try {
          healthService.workout.offData(undefined, callback);
          this.showResult1 = 'offData success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
8. 保存锻炼记录。
  ```
  saveData() {
      let healthSequence = {
          dataType: healthStore.exerciseSequenceHelper.DATA_TYPE,
          dataSourceId: 'xxx',
          localDate: '09/26/2023',
          startTime: 1695740400000, // 2023-9-26 23:00:00
          endTime: 1695769200000, // 2023-9-27 7:00:00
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
      this.showResult1 = 'saveData begin'
      try {
          healthStore.saveData(healthSequence);
          this.showResult1 = 'saveData success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
9. 读取锻炼记录。
  ```
  readData() {
      const startTime = 1698040800000; // 2023-10-23 14:00:00
      const endTime = 1698042600000; // 2023-10-23 14:30:00
  
      const sequenceReadRequest = {
          startTime: startTime,
          endTime: endTime,
          exerciseType: healthStore.exerciseSequenceHelper.badminton.EXERCISE_TYPE,
          count: 1,
          sortOrder: healthStore.SortOrder.DESC,
          readOptions: {
          }
      };
  
      const callback = (samplePoints) => {
          this.showResult1 = JSON.stringify(samplePoints)
      };
      this.showResult1 = 'readData begin'
      try {
          healthStore.readData(sequenceReadRequest, callback);
          this.showResult1 = 'readData success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  },
  ```
10. 停止运动。
  ```
  stop() {
      this.showResult1 = 'stop begin'
      try {
          healthService.workout.stop();
          this.showResult1 = 'stop success'
      } catch (err) {
          this.showResult1 = JSON.stringify(err)
      }
  }
  ```
