---
title: "Analysis of Issues When Apps Are Prohibited from Using Sensors in the Background"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-background-sensors-baned-analysis
fileName: bpta-background-sensors-baned-analysis
lang: en
section: "Best practices > Application Quality > Power Consumption  > Analysis of Applications' Power Consumption"
updated: "2026-11-23 13:53:21"
---
# Analysis of Issues When Apps Are Prohibited from Using Sensors in the Background

#### Introduction to the Problem

Sensors in mobile phones, such as the accelerometer, gyroscope, magnetometer, and ambient light sensor, are important hardware resources used to provide various functions, such as motion detection, orientation sensing, and screen brightness adjustment. These sensors consume battery power and occupy processor resources when running. Therefore, proper management and optimization of sensor resource usage are crucial for improving mobile phone performance and extending battery life.

When an app is running in the foreground, users can directly interact with it. In this case, the app needs to obtain sensor data in real time to provide accurate services. However, when an app is switched to the background, users no longer directly interact with it. In this case, continuing to hold sensor resources may lead to unnecessary resource waste. Therefore, in non-keepalive background scenarios, apps should avoid holding unnecessary sensor resources.

#### Issue Locating Process

#### Self-check During App Development and Debugging

1. Environment preparation: Configure the log capture and log parsing tools on the local host.
  - hilogtool: https://developer.huawei.com/consumer/en/doc/harmonyos-guides/hilog-tool
  - hilog: https://developer.huawei.com/consumer/en/doc/harmonyos-guides/hilog
2. Check whether any sensor is not disabled after all screens of the app are moved to the background.
  - Method 1: Filter logs in real time in the DevEco software log bar (the search bar supports regular expression search): (bundleName).*open the sensor|(bundleName).*close the sensor
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/IRJdRDxYT5ex8406ogEBmQ/en-us_image_0000002795404730.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=C15BFBFAEFAFB4BEB1D619C990737FBCD73E6C6BCFC91DCAF7468E0F5017C925)
  - Method 2: Use the CLI console to filter logs in real time: hdc shell hilog | grep -i "(bundleName).*open the sensor\|(bundleName).*close the sensor"
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/BJS4OStwSsyTysPszxVGcw/en-us_image_0000002823964721.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDD266AEA36826D30234771E2CB437A70EFED9078D7F7B28C36E9697964F036F)
3. Check whether the app has a continuous task running in the background.
  - Filtering keyword: suspend_manager.*(bundleName)
    - The app does not have a continuous task running in the background.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/BfX6Zp0lTmuQIQ22wlk9pw/en-us_image_0000002795404732.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=E08E40C5ACC925EB36C10977FB6BA27C89E4034623CCE0F326B4F945C1763563)
    - The app has a continuous task running in the background.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/-zBrrfKmTOiC2l8hsPGlAA/en-us_image_0000002823964725.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D2F84BFC5C86412052B7D00105608FF4805B93733A1FAFCE4AC08A4E6CC8D7B)
4. If there are sensors that are not disabled after the app is moved to the background and no continuous task is running to keep the app alive, optimize the code to properly use resources.
  - Suggestion: After the app is moved to the background, call sensor.off to disable the sensors.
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

#### App Release Issue Analysis

1. Check the HiLog logs to determine the time when the app is moved to the background.
  - Filter log keywords: suspend_msg.*(bundleName).*state
    - state 2 indicates that the app is in the foreground.
    - state 4 indicates that the app is in the background.
2. Check all logs to find out which sensors are not disabled after the app is moved to the background.
  - Filter log keywords: (bundleName).*open the sensor|(bundleName).*close the sensor
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/Rm5i_dIoS8u8KCULWELYsw/en-us_image_0000002824004707.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=DE93C79A6B949E08EAC065D28A9306DF375FE98B825F64D9404C0CEEAD763789)
3. If there are sensors that are not disabled after the app is moved to the background and no continuous task is running to keep the app alive, optimize the code to properly use resources.
  - Suggestion: After the app is moved to the background, call sensor.off to disable the sensors.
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
