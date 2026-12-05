---
title: "管理运动"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-sport-linkage-manage
fileName: health-wearable-sport-linkage-manage
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Health Service Kit（运动健康服务） > 应用开发 > Wearable应用开发"
updated: "2026-11-30 07:09:21"
---
# 管理运动

#### 场景介绍

从6.1.1(24) 版本开始，支持运动管理。

运动管理包含运动的配置、开启、暂停、恢复、停止，数据订阅、取消订阅和下发融合数据，以及锻炼记录的读写。

#### 接口说明

| 接口名 | 描述 |
| --- | --- |
| [config](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutconfig)(workoutConfig: WorkoutConfig): void | 运动配置。 |
| [start](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutstart)(): StartResult | 开启运动。 |
| [pause](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutpause)(): void | 暂停运动。 |
| [resume](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutresume)(): void | 恢复运动。 |
| [stop](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutstop)(): void | 停止运动。 |
| [onData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutondata)(dataType: undefined, listener: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | 订阅所有类型的数据。 |
| [offData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutoffdata)(dataType: undefined, listener?: Callback<[SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]>): void | 取消订阅所有类型的数据。 |
| [sendData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-workout#workoutsenddata)(sampleReal: [SampleReal](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthservice-lite#samplereal)[]): void | 下发融合数据。 |
| [readData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstorereaddata)<T extends ExerciseSequence>(request: exercisesequencereadrequest, callback: Callback<T[]>): void | 读取最新一条锻炼记录。 |
| [saveData](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/health-api-healthstore#healthstoresavedata)(exerciseSequence: ExerciseSequence): void | 保存锻炼记录。 |

#### 开发前检查

- 完成[申请运动健康服务](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-apply)。
- 需先通过[用户授权](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-litewearable-add-permissions)接口引导用户授权，用户授权应根据[数据权限总览](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-wearable-permission-description)中要求来打开锻炼记录读/写和运动接口控制权限。
- 常见问题请参考[Health Service Kit常见问题](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/health-faqs)。

#### 开发步骤

1. 导入运动健康服务功能模块。
  ```
  import { healthStore, healthService } from '@kit.HealthServiceKit';
  import { common } from '@kit.AbilityKit';
  import { BusinessError, Callback } from '@kit.BasicServicesKit';
  ```
2. 配置运动。
  ```
  private async config(): Promise<void> {
    const workoutOptions: healthService.workout.WorkoutConfig = {
      linkageType: healthService.workout.LinkageType.ACTIVITY_LINK,
      sportType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE.id,
      activityGoals: [
        {
          type: healthService.workout.TargetType.CALORIE,
          value: 100
        }
      ]
    };
    this.showResult1 = 'config begin';
    try {
      await healthService.workout.config(workoutOptions);
      this.showResult1 = 'config success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
3. 开启运动。
  ```
  private async start(): Promise<void> {
    this.showResult1 = 'start begin';
    try {
      const startResult = await healthService.workout.start();
      this.showResult1 = JSON.stringify(startResult);
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
4. 暂停/恢复运动。
  暂停运动。
  ```
  private async pause(): Promise<void> {
    this.showResult1 = 'pause begin';
    try {
      await healthService.workout.pause();
      this.showResult1 = 'pause success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
  恢复运动。
  ```
  private async resume(): Promise<void> {
    this.showResult1 = 'resume begin';
    try {
      await healthService.workout.resume();
      this.showResult1 = 'resume success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
5. 订阅数据，可以实时获取运动数据，并对获取的运动数据进行处理。
  ```
  private async onData(): Promise<void> {
    this.showResult1 = 'onData begin';
    try {
      await healthService.workout.onData(undefined, this.dataCallback);
      this.showResult1 = 'onData success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
6. 下发融合数据（根据需求调整调用时机）。
  ```
  private async sendData(): Promise<void> {
    this.showResult1 = 'sendData begin';
    const sampleReal: healthService.SampleReal = {
      dataType: healthStore.healthDataTypes.WORKOUT,
      time: new Date().getTime(),
      fields: {
        avgShotSpeed: 10
      }
    };
    try {
      await healthService.workout.sendData([sampleReal]);
      this.showResult1 = 'sendData success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
7. 解订阅数据（根据需求调整调用时机）。
  ```
  private async offData(): Promise<void> {
    this.showResult1 = 'offData begin';
    try {
      await healthService.workout.offData(undefined, this.dataCallback);
      this.showResult1 = 'offData success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
8. 保存锻炼记录。
  ```
  private async saveData(): Promise<void> {
    const sequence: healthStore.exerciseSequenceHelper.running.Model = {
      dataType: healthStore.exerciseSequenceHelper.DATA_TYPE,
      dataSourceId: 'xxx',
      localDate: '09/26/2023',
      startTime: 1695740400000,
      endTime: 1695769200000,
      timeZone: '+0800',
      modifiedTime: 1695769200000,
      summaries: {
        distance: {
          totalDistance: 0
        },
        calorie: {
          totalCalories: 0
        },
        speed: {
          avg: 1,
          max: 1.2
        }
      },
      exerciseType: healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE
    };
    this.showResult1 = 'saveData begin';
    try {
      await healthStore.saveData(sequence);
      this.showResult1 = 'saveData success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
9. 读取锻炼记录。
  ```
  private async readData(): Promise<void> {
    const startTime = 1698040800000; // 2023-10-23 14:00:00
    const endTime = 1698042600000; // 2023-10-23 14:30:00
  
    const sequenceReadRequest: healthStore.ExerciseSequenceReadRequest = {
      startTime: startTime,
      endTime: endTime,
      exerciseType:healthStore.exerciseSequenceHelper.running.EXERCISE_TYPE,
      count: 1,
      sortOrder: healthStore.SortOrder.DESC,
      readOptions: {
      }
    };
  
    this.showResult1 = 'readData begin';
    try {
      const samplePoints = await healthStore.readData<healthStore.ExerciseSequence>(sequenceReadRequest);
      this.showResult1 = JSON.stringify(samplePoints);
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
10. 停止运动。
  ```
  private async stop(): Promise<void> {
    this.showResult1 = 'stop begin';
    try {
      await healthService.workout.stop();
      this.showResult1 = 'stop success';
    } catch (err) {
      this.showResult1 = JSON.stringify(err as BusinessError);
    }
  }
  ```
