---
title: "接入手写交互"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/pen-stylus-interaction
fileName: pen-stylus-interaction
lang: cn
section: "指南与API参考 > 指南 > 系统 > 硬件 > Pen Kit（手写笔服务） > 手写功能开发"
updated: "2026-11-30 07:14:46"
---
# 接入手写交互

为实现手写笔的双击、轻捏及传感器数据交互，开发者应用可集成对应接口以订阅相关事件，并通过回调机制触发应用内部指定操作。

#### 接口说明

| 类名 | 接口名 | 说明 |
| --- | --- | --- |
| stylusInteraction | [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractiononsqueeze)(type: 'squeeze', receiver: Callback<[SqueezeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#squeezeevent)>): void | 订阅手写笔轻捏事件。 |
| stylusInteraction | [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionoffsqueeze)(type: 'squeeze', receiver?: Callback<[SqueezeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#squeezeevent)>): void | 取消订阅手写笔轻捏事件。 |
| stylusInteraction | [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionondoubletap)(type: 'doubleTap', receiver: Callback<[DoubleTapEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#doubletapevent)>): void | 订阅手写笔双击事件。 |
| stylusInteraction | [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionoffdoubletap)(type: 'doubleTap', receiver?: Callback<[DoubleTapEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#doubletapevent)>): void | 取消订阅手写笔双击事件。 |
| stylusInteraction | [isSensorSupported](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionissensorsupported)(): boolean | 查询设备是否支持手写笔传感器数据功能。 |
| stylusInteraction | [onAccelerometer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractiononaccelerometer)(receiver: Callback<[AccelerometerEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#accelerometerevent)>): void | 订阅手写笔加速度传感器数据。 |
| stylusInteraction | [offAccelerometer](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionoffaccelerometer)(receiver?: Callback<[AccelerometerEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#accelerometerevent)>): void | 取消订阅手写笔加速度传感器数据。 |
| stylusInteraction | [onGyroscope](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionongyroscope)(receiver: Callback<[GyroscopeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#gyroscopeevent)>): void | 订阅手写笔陀螺仪传感器数据。 |
| stylusInteraction | [offGyroscope](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionoffgyroscope)(receiver?: Callback<[GyroscopeEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#gyroscopeevent)>): void | 取消订阅手写笔陀螺仪传感器数据。 |
| stylusInteraction | [onSensor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractiononsensor)(receiver: Callback<[SensorEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#sensorevent)>): void | 订阅手写笔加速度和陀螺仪传感器数据。 |
| stylusInteraction | [offSensor](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#stylusinteractionoffsensor)(receiver?: Callback<[SensorEvent](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/pen-stylusinteraction#sensorevent)>): void | 取消订阅手写笔加速度和陀螺仪传感器数据。 |

#### 开发步骤

#### 手写笔轻捏事件

1. 导入相关模块。
  ```
  import { stylusInteraction } from '@kit.Penkit';
  ```
2. 订阅手写笔轻捏事件。
  ```
  try {
    stylusInteraction.on('squeeze', (event: stylusInteraction.SqueezeEvent) => {
      console.info(`got squeeze event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
3. 取消订阅手写笔轻捏事件。
  ```
  try {
    stylusInteraction.off('squeeze', (event: stylusInteraction.SqueezeEvent) => {
      console.info(`off squeeze event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```

#### 手写笔双击事件

1. 导入相关模块。
  ```
  import { stylusInteraction } from '@kit.Penkit';
  ```
2. 订阅手写笔双击事件。
  ```
  try {
    stylusInteraction.on('doubleTap', (event: stylusInteraction.DoubleTapEvent) => {
      console.info(`got doubleTap event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
3. 取消订阅手写笔双击事件。
  ```
  try {
    stylusInteraction.off('doubleTap', (event: stylusInteraction.DoubleTapEvent) => {
      console.info(`off doubleTap event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```

#### 手写笔传感器功能

1. 导入相关模块。
  ```
  import { stylusInteraction } from '@kit.Penkit';
  ```
2. 查询设备是否支持手写笔传感器数据功能。
  ```
   try {
     let supported: boolean = stylusInteraction.isSensorSupported();
     console.info(`stylus sensor is supported: ${supported}`);
   } catch (error) {
     console.error(`${error.code}: ${error.message}`);
   }
  ```
3. 订阅手写笔加速度传感器数据。
  ```
  try {
    stylusInteraction.onAccelerometer((event: stylusInteraction.AccelerometerEvent) => {
      console.info(`got accelerometer event, time: ${event.timestamp}`);
      for (let i = 0; i < event.accelerometerData.length; i++) {
        console.info(`accelerometer data: x=${event.accelerometerData[i].x}, y=${event.accelerometerData[i].y}
    , z=${event.accelerometerData[i].z}`);
      }
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
4. 取消订阅手写笔加速度传感器数据。
  ```
  try {
    stylusInteraction.offAccelerometer((event: stylusInteraction.AccelerometerEvent) => {
      console.info(`off accelerometer event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
5. 订阅手写笔陀螺仪传感器数据。
  ```
    try {
      stylusInteraction.onGyroscope((event: stylusInteraction.GyroscopeEvent) => {
        console.info(`got gyroscope event, time: ${event.timestamp}`);
        for (let i = 0; i < event.gyroscopeData.length; i++) {
          console.info(`gyroscope data: x=${event.gyroscopeData[i].x}, y=${event.gyroscopeData[i].y}
  , z=${event.gyroscopeData[i].z}`);
        }
      });
    } catch (error) {
      console.error(`${error.code}: ${error.message}`);
    }
  ```
6. 取消订阅手写笔陀螺仪传感器数据。
  ```
  try {
    stylusInteraction.offGyroscope((event: stylusInteraction.GyroscopeEvent) => {
      console.info(`off gyroscope event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
7. 订阅手写笔加速度和陀螺仪传感器数据。
  ```
  try {
    stylusInteraction.onSensor((event: stylusInteraction.SensorEvent) => {
      console.info(`got sensor event, time: ${event.timestamp}`);
      for (let i = 0; i < event.sensorData.length; i++) {
        let accel = event.sensorData[i].accelerometerData;
        let gyro = event.sensorData[i].gyroscopeData;
        console.info(`sensor data: accel.x=${accel.x}, accel.y=${accel.y}, accel.z=${accel.z}, gyro.x=${gyro.x},
    gyro.y=${gyro.y}, gyro.z=${gyro.z}`);
      }
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
8. 取消订阅手写笔加速度和陀螺仪传感器数据。
  ```
  try {
    stylusInteraction.offSensor((event: stylusInteraction.SensorEvent) => {
      console.info(`off sensor event, time: ${event.timestamp}`);
    });
  } catch (error) {
    console.error(`${error.code}: ${error.message}`);
  }
  ```
