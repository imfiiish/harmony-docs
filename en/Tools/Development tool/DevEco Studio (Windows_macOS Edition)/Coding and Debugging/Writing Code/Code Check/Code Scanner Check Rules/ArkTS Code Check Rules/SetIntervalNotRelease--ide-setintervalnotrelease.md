---
title: "SetIntervalNotRelease"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-setintervalnotrelease
fileName: ide-setintervalnotrelease
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# SetIntervalNotRelease

Call **clearInterval()** in a timely manner after use to release the timer created using **setInterval** and prevent memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "SetIntervalNotRelease",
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
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends UIAbility {
  onCreate(): void {
    let intervalID = setInterval(() => {
      console.log('do every 1s');
    }, 1000);
    clearInterval(intervalID);
  }
}
```

#### Example of Incorrect Code

```
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends UIAbility {
  onCreate(): void {
    let intervalID = setInterval(() => { // leak
      console.log('do every 1s');
    }, 1000);
    clearInterval();
  }
  onDestroy(): void {
    let intervalID = setInterval(() => { // leak
      console.log('do every 1s');
    }, 1000);
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
