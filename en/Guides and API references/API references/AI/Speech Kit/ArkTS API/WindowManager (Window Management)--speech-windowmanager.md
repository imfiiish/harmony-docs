---
title: "WindowManager (Window Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-windowmanager
fileName: speech-windowmanager
lang: en
section: "Guides and API references > API references > AI > Speech Kit > ArkTS API"
updated: "2026-12-02 11:53:36"
---
# WindowManager (Window Management)

Window management class of the TextReader.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { WindowManager } from '@kit.SpeechKit';
```

#### setWindowStage

static setWindowStage(windowStage: window.WindowStage): void

Sets the window manager. This API must be called in the **onWindowStageCreate** method of **EntryAbility**. Otherwise, the TextReader will fail to be initialized by calling [init](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/speech-textreader-api#init). For details about how to set **EntryAbility**, see [UIAbility Lifecycle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-lifecycle).

**Atomic service API:** This API can be used in atomic services since version 5.0.3(15).

**System capability**: SystemCapability.AI.Component.TextReader

**Model restriction:** This API can be used only in the stage model.

**Device behavior differences**: This API is supported on PCs/2-in-1 devices, but does not work on other devices.

**Since:** 5.0.0(12)

**Parameters**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| windowStage | [window.WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) | Yes | Window manager, which manages basic window units, that is, [Window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window) instances. |

**Example**

```
import { AbilityConstant, UIAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { window } from '@kit.ArkUI';
import { WindowManager } from '@kit.SpeechKit';

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    hilog.info(0x0000, 'testTag', 'Ability onCreate');
  }

  onDestroy(): void {
    hilog.info(0x0000, 'testTag', 'Ability onDestroy');
  }

  onWindowStageCreate(windowStage: window.WindowStage): void {
    hilog.info(0x0000, 'testTag', 'Ability onWindowStageCreate');
    WindowManager.setWindowStage(windowStage);

    windowStage.loadContent('pages/Index', (err, data) => {
      if (err) {
        hilog.error(0x0000, 'testTag', `Failed to load the content. Code: ${err.code}, message: ${err.message}.`);
        return;
      }
      hilog.info(0x0000, 'testTag', `Succeeded in loading the content. Data: ${JSON.stringify(data)}.` );
    });
  }

  onWindowStageDestroy(): void {
    hilog.info(0x0000, 'testTag', 'Ability onWindowStageDestroy');
  }

  onForeground(): void {
    hilog.info(0x0000, 'testTag', 'Ability onForeground');
  }

  onBackground(): void {
    hilog.info(0x0000, 'testTag', 'Ability onBackground');
  }
}
```

#### getWindowStage

static getWindowStage(): window.WindowStage

Obtains the window manager.

**Atomic service API:** This API can be used in atomic services since version 5.0.3(15).

**System capability**: SystemCapability.AI.Component.TextReader

**Model restriction:** This API can be used only in the stage model.

**Device behavior differences**: This API is supported on PCs/2-in-1 devices, but does not work on other devices.

**Since:** 5.0.0(12)

**Returns**

| Type | Description |
| --- | --- |
| [window.WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage) | Window manager, which manages basic window units, that is, [Window](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window) instances. |

**Example**

```
import { WindowManager } from '@kit.SpeechKit';

try {
  let windowManager = WindowManager.getWindowStage();
  console.info(`WindowManager succeeded in getting windowStage: ${JSON.stringify(windowManager)}.`);
} catch (e) {
  console.error(`WindowManager failed to get windowStage. Code: ${e.code}, message: ${e.message}.`);
}
```
