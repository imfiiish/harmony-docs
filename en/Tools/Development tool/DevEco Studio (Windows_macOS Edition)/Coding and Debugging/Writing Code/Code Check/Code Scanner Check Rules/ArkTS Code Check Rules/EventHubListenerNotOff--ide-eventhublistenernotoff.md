---
title: "EventHubListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-eventhublistenernotoff
fileName: ide-eventhublistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# EventHubListenerNotOff

[EventHub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-eventhub) is an event communication mechanism based on the publish-subscribe pattern. It is primarily used for data communication between a UIAbility component and the UI. After using the **.on()** method, call the corresponding **.off()** method in a timely manner to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "EventHubListenerNotOff",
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
import { Callback, emitter } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Positive example: Resources are correctly released.
 */
@Component
struct TestRelease {
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  eventFunc3() {
    console.info('eventFunc3 is called');
  }
  aboutToAppear() {
    getContext(this).eventHub.on('myEvent1', this.eventFunc1);
    this.getUIContext().getHostContext()?.eventHub.on('myEvent2', this.eventFunc2);
    this.getUIContext().getHostContext()?.eventHub.on('myEvent3', this.eventFunc3);
  }
  build() {
    Text('EventHubComponent')
  }
  aboutToDisappear() {
    getContext(this).eventHub.off('myEvent1', this.eventFunc1);
    this.getUIContext().getHostContext()?.eventHub.off('myEvent2', this.eventFunc2);
    getContext(this).eventHub.off('myEvent3');
  }
}
```

#### Example of Incorrect Code

```
import { Callback, emitter } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';

/**
 * Negative example: Resources are not released.
 */
@Component
struct TestNotRelease {
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  eventFunc3() {
    console.info('eventFunc3 is called');
  }
  aboutToAppear() {
    getContext(this).eventHub.on('myEvent1', this.eventFunc1); // leak
    this.getUIContext().getHostContext()?.eventHub.on('myEvent2', this.eventFunc2); // leak
    this.getUIContext().getHostContext()?.eventHub.on('myEvent3', this.eventFunc3); // leak
  }
  build() {
    Text('EventHubComponent')
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
