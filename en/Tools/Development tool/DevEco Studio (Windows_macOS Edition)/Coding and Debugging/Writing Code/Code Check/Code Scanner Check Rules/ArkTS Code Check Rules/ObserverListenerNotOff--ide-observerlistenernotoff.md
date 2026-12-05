---
title: "ObserverListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-observerlistenernotoff
fileName: ide-observerlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# ObserverListenerNotOff

[@ohos.telephony.observer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) provides subscription management for telephony service status monitoring, enabling subscriptions to change events such as network status, signal status, and call status. After using the **.on()** method, call the corresponding **.off()** method in a timely manner to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "ObserverListenerNotOff",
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
import { observer } from '@kit.TelephonyKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Positive example: Resources are correctly released.
 */
export class TestRelease extends Ability {
  private observerCB1 = (data: observer.NetworkState) => {
    console.info("on networkStateChange, data:" + JSON.stringify(data));
  }
  private observerCB2 = (data: observer.DataFlowType) => {
    console.info("on networkStateChange, data:" + JSON.stringify(data));
  }
  onCreate(): void {
    observer.on('networkStateChange', this.observerCB1);
    observer.on('cellularDataFlowChange', this.observerCB2);
  }
  onDestroy(): void {
    observer.off('networkStateChange', this.observerCB1);
    observer.off('cellularDataFlowChange', this.observerCB2);
  }
}
```

#### Example of Incorrect Code

```
import { observer } from '@kit.TelephonyKit';
import Ability from '@ohos.app.ability.Ability';

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends Ability {
  private observerCB1 = (data: observer.NetworkState) => {
    console.info("on networkStateChange, data:" + JSON.stringify(data));
  }
  private observerCB2 = (data: observer.DataFlowType) => {
    console.info("on networkStateChange, data:" + JSON.stringify(data));
  }
  onCreate(): void {
    observer.on('networkStateChange', this.observerCB1); // leak
    observer.on('cellularDataFlowChange', this.observerCB2);
  }
  onDestroy(): void {
    observer.off('cellularDataFlowChange', this.observerCB2);
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
