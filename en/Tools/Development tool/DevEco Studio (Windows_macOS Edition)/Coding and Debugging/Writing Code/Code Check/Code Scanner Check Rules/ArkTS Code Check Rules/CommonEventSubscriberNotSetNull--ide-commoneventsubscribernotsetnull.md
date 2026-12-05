---
title: "CommonEventSubscriberNotSetNull"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commoneventsubscribernotsetnull
fileName: ide-commoneventsubscribernotsetnull
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:54"
---
# CommonEventSubscriberNotSetNull

Set **CommonEventSubscriber** objects registered via **commonEventManager.subscribe()** to **null** or undefined after unsubscription to release them, and prevent memory leaks.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "CommonEventSubscriberNotSetNull",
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
import { BusinessError } from '@kit.BasicServicesKit';
import { commonEventManager } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';
import { window } from '@kit.ArkUI';

/**
 * Positive example: The object is correctly set to null.
 */
export default class TestRelease extends UIAbility {
  private subscriber: commonEventManager.CommonEventSubscriber | null = null;
  private subscribeInfo: commonEventManager.CommonEventSubscribeInfo = { events: ['event'] };
  onWindowStageCreate(windowStage: window.WindowStage): void {
    try {
      commonEventManager.createSubscriber(this.subscribeInfo,
        (err: BusinessError, commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
          if(!err) {
            console.info(`Succeeded in creating subscriber.`);
            this.subscriber = commonEventSubscriber;
            try {
              commonEventManager.subscribe(commonEventSubscriber, (err: BusinessError, data: commonEventManager.CommonEventData) => {
                if (err) {
                  console.error(`Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
                  return;
                }
                console.info(`Succeeded in subscribing, data is ${JSON.stringify(data)}`);
              });
            } catch (error) {
              let err: BusinessError = error as BusinessError;
              console.error(`Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
            }
            return;
          }
          console.error(`Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
        });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      console.error(`Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
    }
  }
  onWindowStageDestroy(): void {
    setTimeout(() => {
      try {
        commonEventManager.unsubscribe(this.subscriber, (err: BusinessError) => {
          if (err) {
            console.error(`Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
            return;
          }
          // Set the subscriber to null when it is no longer used to prevent memory leaks.
          this.subscriber = null;
          console.info(`Succeeded in unsubscribing.`);
        });
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
      }
    }, 500);
  }
}
```

#### Example of Incorrect Code

```
import { BusinessError } from '@kit.BasicServicesKit';
import { commonEventManager } from '@kit.BasicServicesKit';
import UIAbility from '@ohos.app.ability.UIAbility';
import { window } from '@kit.ArkUI';

/**
 * Negative example: The object is not set to null after unsubscription.
 */
export class TestNotSetNull extends UIAbility {
  private subscriber: commonEventManager.CommonEventSubscriber | null = null;
  private subscribeInfo: commonEventManager.CommonEventSubscribeInfo = { events: ['event'] };
  onWindowStageCreate(windowStage: window.WindowStage): void {
    try {
      commonEventManager.createSubscriber(this.subscribeInfo,
        (err: BusinessError, commonEventSubscriber: commonEventManager.CommonEventSubscriber) => {
          if(!err) {
            console.info(`Succeeded in creating subscriber.`);
            this.subscriber = commonEventSubscriber;
            try {
              commonEventManager.subscribe(commonEventSubscriber, (err: BusinessError, data: commonEventManager.CommonEventData) => {
                if (err) {
                  console.error(`Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
                  return;
                }
                console.info(`Succeeded in subscribing, data is ${JSON.stringify(data)}`);
              });
            } catch (error) {
              let err: BusinessError = error as BusinessError;
              console.error(`Failed to subscribe. Code is ${err.code}, message is ${err.message}`);
            }
            return;
          }
          console.error(`Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
        });
    } catch (error) {
      let err: BusinessError = error as BusinessError;
      console.error(`Failed to create subscriber. Code is ${err.code}, message is ${err.message}`);
    }
  }
  onWindowStageDestroy(): void {
    setTimeout(() => {
      try {
        commonEventManager.unsubscribe(this.subscriber, (err: BusinessError) => {
          if (err) {
            console.error(`Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
            return;
          }
          console.info(`Succeeded in unsubscribing.`);
        });
      } catch (error) {
        let err: BusinessError = error as BusinessError;
        console.error(`Failed to unsubscribe. Code is ${err.code}, message is ${err.message}`);
      }
    }, 500);
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
