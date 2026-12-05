---
title: "静态场景低功耗规则"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-static-scenarios
fileName: bpta-static-scenarios
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗优化 > 前台任务低功耗 > 前台资源合理使用"
updated: "2026-11-30 08:03:24"
---
# 静态场景低功耗规则

#### 规则

在界面完全静止且无音频输出、资源下载的场景下，三方应用应停止频繁请求显示和sensor等无关资源，不随vsync信号每帧周期性运行，不持续请求sensor等资源。三方应用进程的CPU负载率应低于10%（单核负载）。

#### 开发步骤

静置场景下，三方应用进程不会随着vsync信号每帧周期性运行。以下“案例分析”对此进行详细说明。

在静置场景下，未使用的资源应及时释放。以sensor为例：

1. 按需使用sensor资源，并按需注册SensorId。
  注册监听，通过on()接口实现对传感器的持续监听。设置传感器上报周期interval为200000000纳秒（最小采样周期为5000000纳秒，最大采样周期为200000000纳秒）。
  ```
  import { sensor } from '@kit.SensorServiceKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
    hilog.info(0x0000, 'Sample', 'Succeeded in obtaining data. x: ' + data.x + ' y: ' + data.y + ' z: ' + data.z);
  }, { interval: 200000000 });
  ```

1. 在sensor频次需求较低的场景中，根据需要调整sensor.on()的interval属性，以改变上报频次。
  ```
  sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
    hilog.info(0x0000, 'Sample', 'Succeeded in obtaining data. x: ' + data.x + ' y: ' + data.y + ' z: ' + data.z);
  }, { interval: 200000000 });
  ```
2. 不使用sensor资源时，使用以下接口进行解注册。
  ```
  sensor.off(sensor.SensorId.ACCELEROMETER);
  ```

#### 案例分析

- 开机后，桌面静置。连接Wi-Fi后，lottie动效异常，导致UI和RS空跑。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/6X5IkIPNTP2CEBMPoZd9-w/zh-cn_image_0000002194011528.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA960756F2E3463099C59D6B90CB83F51747867BA48CAF8277C1FDA004FA2B6C)
- 应用静置界面时，应用以120 fps响应vsync事件但无实际显示，导致应用进程和RS负载较高。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/Jidvvpi2RYCwjO2WQoLs9Q/zh-cn_image_0000002229451821.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=D301A45BDDA9A3B54C7D2E48E74894A33EC13E8CE936186ACC6C5F3D0BECF824)

#### 调测验证

- 查看日志：在控制台输入top指令，可直接获取进程负载。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/6RI8LR6TS6m0WqjLVIEWog/zh-cn_image_0000002193851952.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=23CCA61553C1D7C77E3AD73843B6F3BE005E0DCA4B70446466C8D4474E3CB646)
- 抓取trace：通过trace中的进程耗时和绝对耗时，计算进程负载。
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/2BWmIxNdR4SFmnf8naFA2A/zh-cn_image_0000002229337329.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=4DBE7159C8E0E6A1A7E8E24495CEB2A052EB7D7FDD7094A94CBA20D940C8AF92)
