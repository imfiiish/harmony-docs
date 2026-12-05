---
title: "UIExtensionProxyListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-uiextensionproxylistenernotoff
fileName: ide-uiextensionproxylistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# UIExtensionProxyListenerNotOff

Call the corresponding **.off()** method in a timely manner after using **.on()** on **UIExtensionProxy** (which is used for data transmission, subscription, and unsubscription between the component consumer and the launched ability) to unregister the listener and prevent memory leaks.

This rule applies to OpenHarmony app development and must be used together with the OpenHarmony SDK.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "UIExtensionProxyListenerNotOff",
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
/**
 * Positive example: Resources are correctly released.
 */
@Component
struct TestRelease {
  private myProxy: UIExtensionProxy | null = null;
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  build() {
    Column() {
      UIExtensionComponent({
        bundleName: 'com.example.provider',
        abilityName: 'UIExtAbility'
      })
        .width('100%')
        .height(300)
        .backgroundColor(Color.Gray)
        .onRemoteReady((proxy: UIExtensionProxy) => {
          console.info('Remote is ready, saving proxy.');
          this.myProxy = proxy;
          this.myProxy.on('asyncReceiverRegister', this.eventFunc1);
          this.myProxy.on('syncReceiverRegister', this.eventFunc2);
        })
    }
  }
  aboutToDisappear() {
    if (this.myProxy) {
      this.myProxy.off('asyncReceiverRegister', this.eventFunc1);
      this.myProxy.off('syncReceiverRegister', this.eventFunc2);
    }
  }
}
```

#### Example of Incorrect Code

```
/**
 * Negative example: Resources are not released.
 */
@Component
struct TestNotRelease {
  private myProxy: UIExtensionProxy | null = null;
  eventFunc1() {
    console.info('eventFunc1 is called');
  }
  eventFunc2() {
    console.info('eventFunc2 is called');
  }
  build() {
    Column() {
      UIExtensionComponent({
        bundleName: 'com.example.provider',
        abilityName: 'UIExtAbility'
      })
        .width('100%')
        .height(300)
        .backgroundColor(Color.Gray)
        .onRemoteReady((proxy: UIExtensionProxy) => {
          console.info('Remote is ready, saving proxy.');
          this.myProxy = proxy;
          this.myProxy.on('asyncReceiverRegister', this.eventFunc1); // leak
          this.myProxy.on('syncReceiverRegister', this.eventFunc2); // leak
        })
    }
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
