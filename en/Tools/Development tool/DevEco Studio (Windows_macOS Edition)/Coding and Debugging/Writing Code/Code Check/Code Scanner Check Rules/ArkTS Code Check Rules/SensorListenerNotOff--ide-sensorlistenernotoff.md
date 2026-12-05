---
title: "SensorListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-sensorlistenernotoff
fileName: ide-sensorlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# SensorListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [@ohos.sensor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor) module (which provides access to sensor data) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "SensorListenerNotOff",
          "severity": "error",
          "skip": false
        }
      ]
    }
  }
}
```

#### Example of Correct Code

```
import { sensor } from '@kit.SensorServiceKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends Ability {
    private sensorCallBack1 = (data: object) => {
        console.info('Succeeded in getting callback1 data: ' + JSON.stringify(data));
    }
    private sensorCallBack2 = (data: object) => {
        console.info('Succeeded in getting callback2 data: ' + JSON.stringify(data));
    }
    onCreate(): void {
        sensor.on(sensor.SensorId.ACCELEROMETER, this.sensorCallBack1);
        sensor.on(sensor.SensorId.ACCELEROMETER, this.sensorCallBack2);
    }
    onDestroy(): void {
        sensor.off(sensor.SensorId.ACCELEROMETER, this.sensorCallBack1);
        sensor.off(sensor.SensorId.ACCELEROMETER, this.sensorCallBack2);
    }
}
```

#### Example of Incorrect Code

```
import { sensor } from '@kit.SensorServiceKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends Ability {
    private sensorCallBack1 = (data: object) => {
        console.info('Succeeded in getting callback1 data: ' + JSON.stringify(data));
    }
    private sensorCallBack2 = (data: object) => {
        console.info('Succeeded in getting callback2 data: ' + JSON.stringify(data));
    }
    onCreate(): void {
        sensor.on(sensor.SensorId.ACCELEROMETER, this.sensorCallBack1);
        sensor.on(sensor.SensorId.ACCELEROMETER, this.sensorCallBack2); // leak
    }
    onDestroy(): void {
        sensor.off(sensor.SensorId.ACCELEROMETER, this.sensorCallBack1);
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
