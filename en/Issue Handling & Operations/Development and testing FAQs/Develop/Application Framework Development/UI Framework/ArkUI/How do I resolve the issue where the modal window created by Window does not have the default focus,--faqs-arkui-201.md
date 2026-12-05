---
title: "How do I resolve the issue where the modal window created by Window does not have the default focus, leading to unresponsiveness to the back gesture event?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-201
fileName: faqs-arkui-201
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:05"
---
# How do I resolve the issue where the modal window created by Window does not have the default focus, leading to unresponsiveness to the back gesture event?

**Symptom**

The window created by **Window** does not have the default focus, causing the return event to be unresponsive.

**Solution**

Modal windows are typically used for system permission request popups and are, by default, not responsive to the back gesture events. To resolve this, enable back gesture event handling by setting **setDialogBackGestureEnabled(enabled)**. The code snippet is as follows:

```
// EntryAbility.ets
import { UIAbility } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { window } from '@kit.ArkUI';

export default class EntryAbility extends UIAbility {
  onWindowStageCreate(windowStage: window.WindowStage): void {
    console.info('onWindowStageCreate');
    let windowClass: window.Window | undefined = undefined;
    let config: window.Configuration = {
      name: "test",
      windowType: window.WindowType.TYPE_DIALOG,
      ctx: this.context
    };
    try {
      window.createWindow(config, (err: BusinessError, data) => {
        const errCode: number = err.code;
        if (errCode) {
          console.error(`Failed to create the window. Cause code: ${err.code}, message: ${err.message}`);
          return;
        }
        windowClass = data;
        windowClass.setUIContent('pages/Index');
        let enabled = true;
        // Enable response to back gesture event
        let promise = windowClass.setDialogBackGestureEnabled(enabled);
        promise.then(() => {
          console.info('Succeeded in setting dialog window to respond back gesture.');
        }).catch((err: BusinessError) => {
          console.error(`Failed to set dialog window to respond back gesture. Cause code: ${err.code}, message: ${err.message}`);
        });
      });
    } catch (exception) {
      console.error(`Failed to create the window. Cause code: ${exception.code}, message: ${exception.message}`);
    }
  }
}
```

**Reference**

[setDialogBackGestureEnabled](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-window#setdialogbackgestureenabled12)
