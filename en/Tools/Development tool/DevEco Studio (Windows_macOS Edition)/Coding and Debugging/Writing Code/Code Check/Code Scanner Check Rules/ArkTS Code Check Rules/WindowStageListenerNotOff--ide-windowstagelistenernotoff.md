---
title: "WindowStageListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-windowstagelistenernotoff
fileName: ide-windowstagelistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# WindowStageListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) window manager (used to manage **Window** instances) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "WindowStageListenerNotOff",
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
import window from '@ohos.window';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Positive example: Resources are correctly released.
 */
export default class TestRelease extends UIAbility {
    private windowStage: window.WindowStage | null = null;
    private onWindowStageClose = (): void => {
        console.log('window stage close');
    };
    onWindowStageCreate(windowStage: window.WindowStage): void {
        windowStage.on('windowStageEvent', (event: number) => {
            if (event === 1) {
                console.log('SHOWN');
            } else if (event === 4) {
                console.log('HIDDEN');
            }
        });
        this.windowStage = windowStage;
        this.windowStage.on('windowStageClose', this.onWindowStageClose);
    }
    onWindowStageDestroy(): void {
        this.windowStage?.off('windowStageEvent');
        const callback = this.onWindowStageClose;
        this.windowStage?.off('windowStageClose', callback);
    }
}
```

#### Example of Incorrect Code

```
import window from '@ohos.window';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends UIAbility {
    private windowStage: window.WindowStage | null = null;
    private onWindowStageEvent = (): void => {
        console.log('window stage event');
    };
    private onWindowStageEvent2 = (): void => {
        console.log('window stage event');
    };
    onWindowStageCreate(windowStage: window.WindowStage): void {
        windowStage.on('windowStageEvent', this.onWindowStageEvent); // leak
        this.windowStage = windowStage;
        this.windowStage.on('windowStageClose', () => { // leak
            console.log('window stage close');
        });
    }
    onWindowStageDestroy(): void {
        this.windowStage?.off('windowStageEvent', this.onWindowStageEvent2);
        this.windowStage?.off('windowStageClose', () => {
            console.log('window stage close');
        });
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
