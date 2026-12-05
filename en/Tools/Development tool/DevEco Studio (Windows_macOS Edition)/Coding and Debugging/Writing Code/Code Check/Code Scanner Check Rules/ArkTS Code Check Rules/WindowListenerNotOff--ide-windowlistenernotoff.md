---
title: "WindowListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-windowlistenernotoff
fileName: ide-windowlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# WindowListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [Window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window) instance (the basic unit managed by the window manager, which provides **.on()** and **.off()** APIs to listen for changes in window state, size, keyboard events, and avoid area) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "WindowListenerNotOff",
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
    private onAvoidAreaChange = (): void => {
        console.log('avoidAreaChange');
    };
    private onWindowSizeChange = (): void => {
        console.log('windowSizeChange');
    };
    onWindowStageCreate(windowStage: window.WindowStage): void {
        windowStage.getMainWindow().then((win: window.Window) => {
            win.on('avoidAreaChange', this.onAvoidAreaChange);
            win.on('windowSizeChange', this.onWindowSizeChange);
        });
    }
    onWindowStageWillDestroy(windowStage: window.WindowStage): void {
        windowStage.getMainWindow().then((win: window.Window) => {
            win.off('avoidAreaChange', this.onAvoidAreaChange);
            win.off('windowSizeChange');
        });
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
    private onAvoidAreaChange = (): void => {
        console.log('avoidAreaChange');
    };
    private onWindowSizeChange = (): void => {
        console.log('windowSizeChange');
    };
    onWindowStageCreate(windowStage: window.WindowStage): void {
        windowStage.getMainWindow().then((win: window.Window) => {
            win.on('avoidAreaChange', this.onAvoidAreaChange); // leak
            win.on('windowSizeChange', () => { // leak, can not off with lambda
                console.log('windowSizeChange');
            });
        });
    }
    onWindowStageWillDestroy(windowStage: window.WindowStage): void {
        windowStage.getMainWindow().then((win: window.Window) => {
            win.off('windowSizeChange', () => {
                console.log('windowSizeChange');
            });
        });
    }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
