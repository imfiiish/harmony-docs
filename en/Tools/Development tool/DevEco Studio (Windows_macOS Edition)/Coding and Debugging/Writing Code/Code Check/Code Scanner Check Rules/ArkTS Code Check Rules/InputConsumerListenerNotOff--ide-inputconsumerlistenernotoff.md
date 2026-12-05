---
title: "InputConsumerListenerNotOff"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-inputconsumerlistenernotoff
fileName: ide-inputconsumerlistenernotoff
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Scanner Check Rules > ArkTS Code Check Rules"
updated: "2026-12-03 06:51:58"
---
# InputConsumerListenerNotOff

[@ohos.multimodalInput.inputConsumer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputconsumer) is a global shortcut subscription module used for subscribing to key combinations. It also supports volume key interception and listening. After using the **.on()** method, call the corresponding **.off()** method in a timely manner to unregister the listener and prevent memory leaks.

After the **.on()** listener API is called, no alarm is generated as long as the corresponding **.off()** is called (that is, all or some listeners are canceled). An alarm is generated only when no **.off()** API is called in the code.

#### Rule Configuration

```
// rules.json
{
  "rules": {
    "arkts": {
      "ResourceLeak": [
        {
          "ruleId": "InputConsumerListenerNotOff",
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
import { inputConsumer, KeyEvent } from '@kit.InputKit';

/**
 * Positive example: Resources are correctly released.
 */
@Component
struct TestRelease {
  private hotkeyOptions: inputConsumer.HotkeyOptions = {
    preKeys: [2072],
    finalKey: 2042,
    isRepeat: true
  };
  private hotkeyCallback = (hotkeyOptions: inputConsumer.HotkeyOptions) => {
    console.info(`hotkeyOptions: ${JSON.stringify(hotkeyOptions)}`);
  };
  private keyPressedOptions: inputConsumer.KeyPressedConfig = {
    key: 16,
    action: 1,
    isRepeat: false,
  };
  private keyPressedCallback = (event: KeyEvent) => {
    console.info(`Subscribe success ${JSON.stringify(event)}`);
  };
  build() {
    RelativeContainer() {
      Text()
        .onClick(() => {
          try {
            inputConsumer.on('hotkeyChange', this.hotkeyOptions, this.hotkeyCallback);
            inputConsumer.on('keyPressed', this.keyPressedOptions, this.keyPressedCallback);
          } catch (error) {
            console.error(`Subscribe failed, error: ${JSON.stringify(error, [`code`, `message`])}`);
          }
        })
    }
  }
  aboutToDisappear() {
    inputConsumer.off('hotkeyChange', this.hotkeyOptions, this.hotkeyCallback);
    inputConsumer.off('keyPressed', this.keyPressedCallback);
  }
}
```

#### Example of Incorrect Code

```
import { inputConsumer, KeyEvent } from '@kit.InputKit';

/**
 * Negative example: Resources are not released.
 */
@Component
struct TestNotRelease {
  private hotkeyOptions: inputConsumer.HotkeyOptions = {
    preKeys: [2072],
    finalKey: 2042,
    isRepeat: true
  };
  private hotkeyCallback = (hotkeyOptions: inputConsumer.HotkeyOptions) => {
    console.info(`hotkeyOptions: ${JSON.stringify(hotkeyOptions)}`);
  };
  private keyPressedOptions: inputConsumer.KeyPressedConfig = {
    key: 16,
    action: 1,
    isRepeat: false,
  };
  private keyPressedCallback = (event: KeyEvent) => {
    console.info(`Subscribe success ${JSON.stringify(event)}`);
  };
  aboutToAppear() {
    inputConsumer.on('hotkeyChange', this.hotkeyOptions, this.hotkeyCallback); // leak
    inputConsumer.on('keyPressed', this.keyPressedOptions, this.keyPressedCallback); // leak
  }
  build() {
    Text('build')
  }
}
```

For details about how to configure Code Scanner check rules, see [Using codescanner](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-codescanner).
