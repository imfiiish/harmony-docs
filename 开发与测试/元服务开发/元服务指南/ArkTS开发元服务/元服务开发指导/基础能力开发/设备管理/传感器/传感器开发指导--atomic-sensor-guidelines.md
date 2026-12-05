---
title: "传感器开发指导"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-atomic-service/atomic-sensor-guidelines
fileName: atomic-sensor-guidelines
lang: cn
section: "开发与测试 > 元服务开发 > 元服务指南 > ArkTS开发元服务 > 元服务开发指导 > 基础能力开发 > 设备管理 > 传感器"
updated: "2026-11-27 07:15:14"
---
# 传感器开发指导

#### 场景介绍

当设备需要获取传感器数据时，可以使用sensor模块，例如：通过订阅方向传感器数据感知用户设备当前的朝向。

详细的接口介绍请参考[Sensor接口](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-sensor)。

#### 接口说明

| 模块 | 接口名 | 描述 |
| --- | --- | --- |
| ohos.sensor | sensor.on(sensorId, callback:AsyncCallback<Response>): void | 持续监听传感器数据变化。 |
| ohos.sensor | sensor.off(sensorId, callback?:AsyncCallback<void>): void | 注销传感器数据的监听。 |

#### 开发步骤

开发步骤以加速度传感器ACCELEROMETER为例。

1. 导入模块。
  ```
  import sensor from '@ohos.sensor';
  ```
2. 检查是否已经配置相应权限。
3. 注册监听。通过on()接口，实现对传感器的持续监听，将传感器上报频率等级设为”game“。
  ```
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
      console.info("Succeeded in obtaining data. x: " + data.x + " y: " + data.y + " z: " + data.z);
  }, { interval: 'game' });
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/PyQ1wPHQQ8KG7zcZq7mfoQ/zh-cn_image_0000002825338313.png?HW-CC-KV=V1&HW-CC-Date=20261205T121328Z&HW-CC-Expire=31536000000&HW-CC-Sign=1AABC266BF368B7908A51306D1D413B2C1A827509AE52A1478B27F72D43A4C1E)
4. 取消持续监听。
  ```
  sensor.off(sensor.SensorId.ACCELEROMETER);
  ```
