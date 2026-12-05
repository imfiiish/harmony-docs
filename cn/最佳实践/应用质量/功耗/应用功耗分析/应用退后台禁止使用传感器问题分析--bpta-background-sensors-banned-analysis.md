---
title: "应用退后台禁止使用传感器问题分析"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-app-quality/bpta-background-sensors-banned-analysis
fileName: bpta-background-sensors-banned-analysis
lang: cn
section: "最佳实践 > 应用质量 > 功耗 > 应用功耗分析"
updated: "2026-11-30 08:03:19"
---
# 应用退后台禁止使用传感器问题分析

#### 应用退后台禁止使用传感器介绍

手机中的传感器（如加速度计、陀螺仪、磁力计、环境光传感器等）是重要的硬件资源，用于提供各种功能，如运动检测、方向感知、屏幕亮度调整等。这些传感器在运行时会消耗电池电量，并占用处理器资源。因此，合理管理和优化传感器资源的使用对于提升手机性能和延长电池寿命至关重要。

当应用在前台运行时，用户可以直接与之交互，此时应用需要实时获取传感器数据以提供准确的服务。然而，当应用切换到后台时，用户不再直接与之交互，此时继续持有传感器资源可能会导致不必要的资源浪费。因此，在后台非保活场景下，应避免应用持有不必要的传感器资源。

#### 问题定位流程

#### 应用开发调试阶段自检

1. 环境准备：本地配置好日志抓取和日志解析工具
  - hilogtool：https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/hilog-tool
  - hilog：https://developer.huawei.com/consumer/cn/doc/harmonyos-guides/hilog
2. 判断应用内所有界面退后台后，是否存在传感器没有关闭的行为
  - 方法一：通过DevEco软件日志栏中实时过滤(搜索栏支持正则匹配搜索)：(bundleName).*open the sensor|(bundleName).*close the sensor
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/EENqWW6hQbGN57bRoGijWg/zh-cn_image_0000002555614824.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=906623048A05D5A72AB530411A254B1B2CD60B545F2569DEBAE8D19AE199AC46)
  - 方法二：本地使用命令行控制台实时过滤日志：hdc shell hilog | grep -i "(bundleName).*open the sensor\|(bundleName).*close the sensor"
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/FucI-eiYSm6YRjJyKnDS6w/zh-cn_image_0000002586174413.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=852D58455E5646486B0A6AAB67560CDB8A9C7A01C672AE3513B808D851CA0FC6)
3. 判断应用在后台是否存在长时任务
  - 过滤关键词：suspend_manager.*(bundleName)
    - 应用后台不存在长时任务
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/4EfcUo_FRkeIZ2wT5A58AQ/zh-cn_image_0000002586294373.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=F342C7343807C2E66A468CEF89CC6F2AD90A2C815E007311131EF4A27743ADFF)
    - 应用后台存在长时任务
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2/v3/YXDwEF5xTPm9Qejdc4wcxQ/zh-cn_image_0000002555774456.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=A5954ACCE9D7E5F6D216A4E1C4EDCD6677FE6975EB86D3ECE357C7460EEF90C7)
4. 如果存在应用退后台后还存在没有关闭的传感器，并且没有长时任务保活，需要进行优化，合理使用资源
  - 优化建议：在应用退后台后主动调用sensor.off关闭传感器
  ```
  import { UIAbility } from '@kit.AbilityKit';
  import { sensor } from '@kit.SensorServiceKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  export default class EntryAbility extends UIAbility {
      // ...
      onForeground(): void {
        try {
          //In the foreground, listen to the required type of sensor based on the service requirements
          sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
            console.info("Succeeded in obtaining data.x:" + data.x + "y:" + data.y + "z:" + data.z);
          }, {
            interval: 100000000
          });
      } catch (error) {
          let err = error as BusinessError;
          hilog.warn(0x000, 'testTag', `sensor on failed, code=${err.code}, message=${err.message}`);
      }
  }
    onBackground(): void {
      try {
        //The backstage cancels the listening
        sensor.off(sensor.SensorId.ACCELEROMETER);
      } catch (error) {
        let err = error as BusinessError;
        hilog.warn(0x000, 'testTag', `sensor off failed, code=${err.code}, message=${err.message}`);
      }
    }
  }
  ```

#### 应用上架问题分析

1. 先通过hilog日志判断退后台的时间点。
  - 过滤日志关键词：suspend_msg.*(bundleName).*state
    - state 2 表示应用处于前台
    - state 4 表示应用处于后台
2. 通过所有日志查看哪些传感器在退后台后没有关闭。
  - 过滤日志关键词：(bundleName).*open the sensor|(bundleName).*close the sensor
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ezuqp-D5TLSNE39_GpVpVA/zh-cn_image_0000002555614826.png?HW-CC-KV=V1&HW-CC-Date=20261205T121456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B11D6A99CE65D2C44FE84C12C59DE12742C9270DF211B5293834B8F933EF0F16)
3. 如果存在应用退后台后还存在没有关闭的传感器，并且没有长时任务保活，需要进行优化，合理使用资源。
  - 优化建议：在应用退后台后主动调用sensor.off关闭传感器
    ```
    import { UIAbility } from '@kit.AbilityKit';
    import { sensor } from '@kit.SensorServiceKit';
    import { BusinessError } from '@kit.BasicServicesKit';
    export default class EntryAbility extends UIAbility {
        // ...
        onForeground(): void {
          try {
            //In the foreground, listen to the required type of sensor based on the service requirements
            sensor.on(sensor.SensorId.ACCELEROMETER, (data: sensor.AccelerometerResponse) => {
              console.info("Succeeded in obtaining data.x:" + data.x + "y:" + data.y + "z:" + data.z);
            }, {
              interval: 100000000
            });
        } catch (error) {
            let err = error as BusinessError;
            hilog.warn(0x000, 'testTag', `sensor on failed, code=${err.code}, message=${err.message}`);
        }
    }
      onBackground(): void {
        try {
          //The backstage cancels the listening
          sensor.off(sensor.SensorId.ACCELEROMETER);
        } catch (error) {
          let err = error as BusinessError;
          hilog.warn(0x000, 'testTag', `sensor off failed, code=${err.code}, message=${err.message}`);
        }
      }
    }
    ```
