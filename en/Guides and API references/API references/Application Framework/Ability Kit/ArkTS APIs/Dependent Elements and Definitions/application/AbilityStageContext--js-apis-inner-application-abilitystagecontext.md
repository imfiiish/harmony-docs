---
title: "AbilityStageContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystagecontext
fileName: js-apis-inner-application-abilitystagecontext
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 11:59:33"
---
# AbilityStageContext

The AbilityStageContext module implements the context of an ability stage. It inherits from [Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context).

This module provides APIs for accessing a specific ability stage. You can use the APIs to obtain the ModuleInfo object and environment configuration of an ability stage.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { common } from '@kit.AbilityKit';
```

#### Properties

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| currentHapModuleInfo | [HapModuleInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-hapmoduleinfo) | No | No | ModuleInfo object corresponding to the ability stage. |
| config | [Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-configuration) | No | No | Environment variables. |

**Example**

```
import { AbilityStage } from '@kit.AbilityKit';

class MyAbilityStage extends AbilityStage {
  onCreate() {
    let abilityStageContext = this.context;
    // Obtain the current module name.
    let name = abilityStageContext.currentHapModuleInfo.name;
    // Obtain the current language.
    let language = abilityStageContext.config.language;
  }
}
```
