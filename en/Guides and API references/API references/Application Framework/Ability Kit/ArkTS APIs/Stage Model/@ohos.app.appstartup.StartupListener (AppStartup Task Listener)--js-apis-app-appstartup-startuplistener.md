---
title: "@ohos.app.appstartup.StartupListener (AppStartup Task Listener)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-appstartup-startuplistener
fileName: js-apis-app-appstartup-startuplistener
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:59:08"
---
# @ohos.app.appstartup.StartupListener (AppStartup Task Listener)

The module defines the task listener used in [App Startup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-startup).

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { StartupListener } from '@kit.AbilityKit';
```

#### StartupListener.onCompleted

onCompleted?(error: BusinessError<void>): void

Called when all startup tasks are complete.

**System capability**: SystemCapability.Ability.AppStartup

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| error | [BusinessError<void>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#businesserror) | Yes | Error message. |

**Example**

```
import { StartupConfig, StartupConfigEntry, StartupListener } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class MyStartupConfigEntry extends StartupConfigEntry {
  onConfig() {
    hilog.info(0x0000, 'testTag', `onConfig`);
    let onCompletedCallback = (error: BusinessError<void>) => {
      hilog.info(0x0000, 'testTag', `onCompletedCallback`);
      if (error) {
        hilog.error(0x0000, 'testTag', 'onCompletedCallback: %{public}d, message: %{public}s', error.code,
          error.message);
      } else {
        hilog.info(0x0000, 'testTag', `onCompletedCallback: success.`);
      }
    };
    let startupListener: StartupListener = {
      'onCompleted': onCompletedCallback
    };
    let config: StartupConfig = {
      'timeoutMs': 10000,
      'startupListener': startupListener
    };
    return config;
  }
}
```
