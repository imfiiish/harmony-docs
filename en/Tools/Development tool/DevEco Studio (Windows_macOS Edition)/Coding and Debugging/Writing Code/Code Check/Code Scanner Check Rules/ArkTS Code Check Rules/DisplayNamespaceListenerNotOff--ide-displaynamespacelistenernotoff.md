---
title: "DisplayNamespaceListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-displaynamespacelistenernotoff
fileName: ide-displaynamespacelistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:57"
---
# DisplayNamespaceListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [@ohos.display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-display) module (providing basic capabilities for managing display devices) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "DisplayNamespaceListenerNotOff",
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
import { Callback } from '@kit.BasicServicesKit';
import display from '@ohos.display';
import Ability from '@ohos.app.ability.Ability';

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends Ability {
    private displayCallback: Callback<number> = (data: number) => {
        console.info(`Listening enabled. Data: ${data}`);
    };
    onCreate(): void {
        display.on('add', this.displayCallback);
        display.on('remove', this.displayCallback);
    }
    onDestroy(): void {
        display.off('add', this.displayCallback);
        display.off('remove', this.displayCallback);
    }
}
```

#### Example of Incorrect Code

```
import { Callback } from '@kit.BasicServicesKit';
import display from '@ohos.display';
import Ability from '@ohos.app.ability.Ability';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends Ability {
    private displayCallback: Callback<number> = (data: number) => {
        console.info(`Listening enabled. Data: ${data}`);
    };
    onCreate(): void {
        display.on('add', this.displayCallback); // leak
        display.on('remove', this.displayCallback); // leak
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
