---
title: "Sensor Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-sensor-guidelines
fileName: atomic-sensor-guidelines
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Device Management > Sensor"
updated: "2026-11-19 02:50:27"
---
# Sensor Development

#### When to Use

When an application needs to obtain sensor data, it can use the sensor module. For example, an application can subscribe to orientation sensor data to detect the current orientation of the user's device.

For details about the APIs, see [@ohos.sensor (Sensor)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor).

#### Available APIs

| Module | Name | Description |
| --- | --- | --- |
| ohos.sensor | sensor.on(sensorId, callback:AsyncCallback<Response>): void | Enables listening for data changes of the specified type of sensor. |
| ohos.sensor | sensor.off(sensorId, callback?:AsyncCallback<void>): void | Disables listening for data changes of the specified type of sensor. |

#### How to Develop

The acceleration sensor is used as an example.

1. Import the required module.
  ```
  import sensor from '@ohos.sensor';
  ```
2. Check whether the corresponding permission has been granted.
3. Register a listener. The **on()** API is used to continuously listen for data changes of the sensor. The sensor reporting interval is set to **game**.
  ```
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
      console.info("Succeeded in obtaining data. x: " + data.x + " y: " + data.y + " z: " + data.z);
  }, { interval: 'game' });
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9a/v3/19XU_-waR-2qf0FLsYS6WA/en-us_image_0000002787027428.png?HW-CC-KV=V1&HW-CC-Date=20261205T130652Z&HW-CC-Expire=31536000000&HW-CC-Sign=D35555FBCBB16DA5ED16BCE18D9BE85969EEDB812457211D163A2452D9B30E78)
4. Disable listening for sensor status changes.
  ```
  sensor.off(sensor.SensorId.ACCELEROMETER);
  ```
