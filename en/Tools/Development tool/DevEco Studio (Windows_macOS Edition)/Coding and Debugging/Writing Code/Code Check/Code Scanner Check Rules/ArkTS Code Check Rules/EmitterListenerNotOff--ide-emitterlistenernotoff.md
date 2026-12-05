---
title: "EmitterListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emitterlistenernotoff
fileName: ide-emitterlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# EmitterListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on the [@ohos.events.emitter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-emitter) module (providing capabilities to send and handle events between different threads in the same process or within a single thread) to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "EmitterListenerNotOff",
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
@Sendable
class Sample {
  constructor() {
    this.count = 100;
  }
  printCount() {
    console.info('Print count : ' + this.count);
  }
  count: number;
}

/**
 * Positive example: Resources are correctly released.
 */
export default class TestRelease extends UIAbility {
  private eventIdInstanceField = 'eventIdInstanceField';
  private emitterIdCallBack: Callback<emitter.GenericEventData<Sample>> = (eventData: emitter.GenericEventData<Sample>): void => {
    console.info(`eventData: ${JSON.stringify(eventData?.data)}`);
    if (eventData?.data instanceof Sample) {
      eventData?.data?.printCount();
    }
  }
  onCreate(): void {
    emitter.on(this.eventIdInstanceField, this.emitterIdCallBack);
    emitter.on({ eventId: 2 }, () => {});
    this.registerWithId('eventIdParam');
  }
  onDestroy(): void {
    emitter.off(this.eventIdInstanceField, this.emitterIdCallBack);
    emitter.off(2);
    this.unregisterWithId('eventIdParam');
  }
  registerWithId(eventId: string) {
    emitter.on(eventId, this.emitterIdCallBack);
  }
  unregisterWithId(eventId: string) {
    emitter.off(eventId, this.emitterIdCallBack);
  }
}
```

#### Example of Incorrect Code

```
import { Callback, emitter } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';
@Sendable
class Sample {
  constructor() {
    this.count = 100;
  }
  printCount() {
    console.info('Print count : ' + this.count);
  }
  count: number;
}

/**
 * Negative example: Resources are not released.
 */
export class TestNotRelease extends UIAbility {
  private eventIdInstanceField = 'eventIdInstanceField';
  private emitterIdCallBack: Callback<emitter.GenericEventData<Sample>> = (eventData: emitter.GenericEventData<Sample>): void => {
    console.info(`eventData: ${JSON.stringify(eventData?.data)}`);
    if (eventData?.data instanceof Sample) {
      eventData?.data?.printCount();
    }
  }
  onCreate(): void {
    emitter.on(this.eventIdInstanceField, this.emitterIdCallBack); // leak
    emitter.on({ eventId: 4 }, () => {}); // leak
    this.registerWithId('eventIdParam');
  }
  registerWithId(eventId: string) {
    emitter.on(eventId, this.emitterIdCallBack); // leak
  }
  unregisterWithId(eventId: string) {
    emitter.off(eventId, this.emitterIdCallBack);
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
