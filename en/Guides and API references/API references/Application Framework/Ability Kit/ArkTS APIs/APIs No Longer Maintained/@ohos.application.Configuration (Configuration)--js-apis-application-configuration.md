---
title: "@ohos.application.Configuration (Configuration)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-configuration
fileName: js-apis-application-configuration
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:57:10"
---
# @ohos.application.Configuration (Configuration)

The module defines environment change information. Configuration is an interface definition and is used only for field declaration.

The initial APIs of this module are supported since API version 8. Newly added APIs will be marked with a superscript to indicate their earliest API version.

This module is deprecated since API version 9. You are advised to use [@ohos.app.ability.Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration) instead.

#### Modules to Import

```
import Configuration from '@ohos.application.Configuration';
```

#### Configuration

**System capability**: SystemCapability.Ability.AbilityBase

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| language8+ | string | No | Yes | Language of the application, for example, **zh**. |
| colorMode8+ | [ConfigurationConstant.ColorMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-configurationconstant#colormode) | No | Yes | Color mode, which can be **COLOR_MODE_LIGHT** or **COLOR_MODE_DARK**. The default value is **COLOR_MODE_LIGHT**. |

For details about the fields, see the **ohos.application.Configuration.d.ts** file.

**Example**

```
import UIAbility from '@ohos.app.ability.UIAbility';
import AbilityConstant from '@ohos.app.ability.AbilityConstant';
import EnvironmentCallback from '@ohos.app.ability.EnvironmentCallback';
import Want from '@ohos.app.ability.Want';
import Window from '@ohos.window';
import { BusinessError } from '@ohos.base';

export default class EntryAbility extends UIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam) {
  }

  onDestroy() {
  }

  onWindowStageCreate(windowStage: Window.WindowStage) {
    let envCallback: EnvironmentCallback = {
      onConfigurationUpdated(config) {
        console.info(`envCallback onConfigurationUpdated success: ${JSON.stringify(config)}`);
        let language = config.language;
        let colorMode = config.colorMode;
      },
      onMemoryLevel(level) {
        console.info(`onMemoryLevel level: ${JSON.stringify(level)}`);
      }
    };

    let applicationContext = this.context.getApplicationContext();
    try {
      applicationContext.on('environment', envCallback);
    } catch (paramError) {
      console.error(`error: ${(paramError as BusinessError).code}, ${(paramError as BusinessError).message}`);
    }

    windowStage.loadContent('pages/index', (err, data) => {
      if (err.code) {
        console.error(`failed to load the content, error: ${JSON.stringify(err)}`);
        return;
      }
      console.info(`Succeeded in loading the content, data: ${JSON.stringify(data)}`);
    });
  }
}
```
