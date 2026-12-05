---
title: "Long-Running Task Development Guide (TaskPool)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/long-time-task-guide
fileName: long-time-task-guide
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Multithreaded Development > Concurrency in Continuous Tasks"
updated: "2026-12-02 11:51:30"
---
# Long-Running Task Development Guide (TaskPool)

This section provides a development guide for continuous tasks using TaskPool, with the example of periodically collecting sensor data.

#### Using TaskPool to Listen for Sensor Data

1. Import the required module.
  ```
  import { sensor } from '@kit.SensorServiceKit';
  import { taskpool } from '@kit.ArkTS';
  import { BusinessError, emitter } from '@kit.BasicServicesKit';
  ```
2. Define a continuous task to listen for sensor data internally and register a destruction notification via emitter.
  ```
  @Concurrent
  async function sensorListener(): Promise<void> {
    sensor.on(sensor.SensorId.ACCELEROMETER, (data) => {
      emitter.emit({ eventId: 0 }, { data: data });
    }, { interval: 1000000000 });
  
    emitter.on({ eventId: 1 }, () => {
      sensor.off(sensor.SensorId.ACCELEROMETER)
      emitter.off(1)
    })
  }
  ```
3. Add the ohos.permission.ACCELEROMETER permission to the application. In the "module" field of module.json5, add the "requestPermissions" field as shown in the following code example to configure the related permission.
  ```
  "requestPermissions": [
    {
      "name": "ohos.permission.ACCELEROMETER"
    }
  ]
  ```
4. Define the registration and destruction behavior in the host thread.
  - Registration: Initiate the continuous task and receive listening data via emitter.
  - Destruction: Send an event to cancel sensor listening and terminate the continuous task.
  ```
  import { sensor } from '@kit.SensorServiceKit';
  import { taskpool } from '@kit.ArkTS';
  import { BusinessError, emitter } from '@kit.BasicServicesKit';
  
  @Concurrent
  async function sensorListener(): Promise<void> {
    sensor.on(sensor.SensorId.ACCELEROMETER, (data) => {
      emitter.emit({ eventId: 0 }, { data: data });
    }, { interval: 1000000000 });
  
    emitter.on({ eventId: 1 }, () => {
      sensor.off(sensor.SensorId.ACCELEROMETER)
      emitter.off(1)
    })
  }
  
  @Entry
  @Component
  struct Index {
    sensorTask?: taskpool.LongTask
    @State addListener: string = 'Add listener';
    @State deleteListener: string = 'Delete listener';
  
    build() {
      Column() {
        Text(this.addListener)
          .id('Add listener')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            this.sensorTask = new taskpool.LongTask(sensorListener);
            emitter.on({ eventId: 0 }, (data) => {
              // Do something here
              console.info(`Receive ACCELEROMETER data: {${data.data?.x}, ${data.data?.y}, ${data.data?.z}}`);
            });
            taskpool.execute(this.sensorTask).then(() => {
              this.addListener = 'success';
              console.info('Add listener of ACCELEROMETER success');
            }).catch((e: BusinessError) => {
              this.addListener = 'failed';
            })
          })
        Text(this.deleteListener)
          .id('Delete listener')
          .fontSize(50)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            emitter.emit({ eventId: 1 });
            emitter.off(0);
            if (this.sensorTask != undefined) {
              taskpool.terminateTask(this.sensorTask);
              this.deleteListener = 'success';
            } else {
              console.error('sensorTask is undefined.');
              this.deleteListener = 'failed';
            }
          })
      }
      .height('100%')
      .width('100%')
    }
  }
  ```
