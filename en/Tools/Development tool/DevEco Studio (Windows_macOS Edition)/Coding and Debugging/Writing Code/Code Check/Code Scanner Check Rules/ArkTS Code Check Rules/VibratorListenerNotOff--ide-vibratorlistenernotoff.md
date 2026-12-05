---
title: "VibratorListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-vibratorlistenernotoff
fileName: ide-vibratorlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# VibratorListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [@ohos.vibrator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator) module (providing the capability to control device motor vibration) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "VibratorListenerNotOff",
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
import { vibrator } from '@kit.SensorServiceKit';
import Ability from '@ohos.app.ability.Ability';
enum eType {
  type = 'vibratorStateChange'
}

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends Ability {
  private vibratorCallBack1 = (data: vibrator.VibratorStatusEvent) => {
    console.info('vibrator state callback1 info:', JSON.stringify(data));
  }
  private vibratorCallBack2 = (data: vibrator.VibratorStatusEvent) => {
    console.info('vibrator state callback2 info:', JSON.stringify(data));
  }
  onCreate(): void {
    vibrator.on('vibratorStateChange', this.vibratorCallBack1);
    vibrator.on(eType.type, this.vibratorCallBack2);
  }
  onDestroy(): void {
    vibrator.off('vibratorStateChange', this.vibratorCallBack1);
    vibrator.off(eType.type, this.vibratorCallBack2);
  }
}
```

#### Example of Incorrect Code

```
import { vibrator } from '@kit.SensorServiceKit';
import Ability from '@ohos.app.ability.Ability';
enum eType {
  type = 'vibratorStateChange'
}

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends Ability {
  private vibratorCallBack1 = (data: vibrator.VibratorStatusEvent) => {
    console.info('vibrator state callback1 info:', JSON.stringify(data));
  }
  private vibratorCallBack2 = (data: vibrator.VibratorStatusEvent) => {
    console.info('vibrator state callback2 info:', JSON.stringify(data));
  }
  onCreate(): void {
    vibrator.on('vibratorStateChange', this.vibratorCallBack1); // leak
    vibrator.on(eType.type, this.vibratorCallBack2); // leak
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
