---
title: "Low-Power Rules in Static Scenarios"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-static-scenarios
fileName: bpta-static-scenarios
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Foreground Tasks > Proper Use of Foreground Resources"
updated: "2026-11-23 13:53:26"
---
# Low-Power Rules in Static Scenarios

#### Rules

In scenarios where the UI is completely static and there is no audio output or resource downloading, third-party apps are prohibited from:

- Issuing frequent requests for non-essential resources such as display and sensor.
- Executing code on every VSync frame.
- Maintaining continuous sensor resource polling.
- Exceeding a CPU load rate of 10% (single-core load).

#### How to Develop

In static UI scenarios, third-party app processes do not run periodically with each VSync signal. Section "Case Analysis" below details this.

The following uses the sensor as an example to describe how to release unused resources in a timely manner.

1. Use sensor resources and register sensor IDs as required.
  Register a listener to continuously listen for sensor events via **on()**. Set the interval (**interval**) at which sensor events are reported to 200000000 ns (value range: [5000000 ns, 200000000 ns]).
  ```
  import { sensor } from '@kit.SensorServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
    hilog.info(0x0000, 'Sample', 'Succeeded in obtaining data. x: ' + data.x + ' y: ' + data.y + ' z: ' + data.z);
  }, { interval: 200000000 });
  ```

1. In scenarios where sensor reporting frequency is low, adjust the reporting interval by modifying the interval attribute of sensor.on().
  ```
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
    hilog.info(0x0000, 'Sample', 'Succeeded in obtaining data. x: ' + data.x + ' y: ' + data.y + ' z: ' + data.z);
  }, { interval: 200000000 });
  ```
2. If sensor resources are not used, call the following API to deregister the sensor:
  ```
  sensor.off(sensor.SensorId.ACCELEROMETER);
  ```

#### Case Analysis

- After the device is powered on, the home screen remains idle. After the device is connected to Wi-Fi, the Lottie animation malfunctions, causing the UI and RS to run unnecessarily.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/1fGOgDx6T7O-pg6wucBV9g/en-us_image_0000002823964861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=A6A71FB75550A74CB3F51CCA44582E1C6D52195D112AE4B27B1B81A9230BE205)
- When the app is in an idle state (static UI), it continues to respond to VSync events at 120 fps without actual content updates, leading to high CPU loads on both the app process and the RS.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/hHYcojUcQAG4WfWdjxmxJA/en-us_image_0000002824004847.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=673C92EE86456E44C3BEEB2779427767CCA58B20C124AA5092303E057891AD49)

#### Debugging and Verification

- View logs: Run the top command on the console to obtain the process load.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/5chdUdctSv23TvysXoz4oA/en-us_image_0000002795404874.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=114363A52CF7F2B9594B2413713A69036B39682B3C842BC037B61F90D65120D2)
- Capture traces: Calculate the process load based on the process elapsed time and absolute time from the trace data.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/BvDCztjvQLeUiLtzLFoNlw/en-us_image_0000002795564810.png?HW-CC-KV=V1&HW-CC-Date=20261205T130730Z&HW-CC-Expire=31536000000&HW-CC-Sign=E60E5FA7954AD69225A215D5C1288F093E20BB5B891D37F1127CE66A236EC41E)
