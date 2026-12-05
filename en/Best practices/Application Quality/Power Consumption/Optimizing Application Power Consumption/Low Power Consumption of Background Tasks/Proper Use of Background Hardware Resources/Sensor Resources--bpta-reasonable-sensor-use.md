---
title: "Sensor Resources"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-sensor-use
fileName: bpta-reasonable-sensor-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Hardware Resources"
updated: "2026-11-23 13:53:28"
---
# Sensor Resources

When an application moves to the background, the use of sensor resources is prohibited. If there is a legitimate service requirement, sensor information can be obtained in the locked-screen state after applying for a background continuous task.

#### Constraints

When an application moves to the background, the use of sensor resources is prohibited. If there is a legitimate service requirement, sensor information can be obtained in the locked-screen state after applying for a background continuous task.

#### Example

```
import { UIAbility } from '@kit.AbilityKit';
import { sensor } from '@kit.SensorServiceKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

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

For details about how to use the sensor development APIs, see [Sensor Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sensor-guidelines).
