---
title: "AbilityMonitor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitymonitor
fileName: js-apis-inner-application-abilitymonitor
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 11:59:12"
---
# AbilityMonitor

This module provides the capability to monitor the lifecycle state changes of a specified [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability). You can use AbilityMonitor as an input parameter of [abilityDelegator.addAbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#addabilitymonitor) to register the listener.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { abilityDelegatorRegistry } from '@kit.TestKit';
```

#### Usage

It can be used as an input parameter of [addAbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#addabilitymonitor) in abilityDelegator to monitor the lifecycle state changes of a specified UIAbility.

#### AbilityMonitor

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read Only | Optional | Description |
| --- | --- | --- | --- | --- |
| abilityName | string | No | No | Name of the UIAbility object to be listened. |
| moduleName | string | No | Yes | Module name of the UIAbility object. |
| onAbilityCreate | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the UIAbility object is created. |
| onAbilityForeground | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the UIAbility object transitions to the foreground. |
| onAbilityBackground | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the UIAbility object transitions to the background. |
| onAbilityDestroy | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the UIAbility object is destroyed. |
| onWindowStageCreate | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when a WindowStage instance is created. |
| onWindowStageRestore | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the page stack is restored for the target UIAbility during cross-device migration. |
| onWindowStageDestroy | (ability: [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability)) => void | No | Yes | Callback invoked when the WindowStage instance is destroyed. |

**Example**

```
import { abilityDelegatorRegistry } from '@kit.TestKit';
import { UIAbility } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

function onAbilityCreateCallback(data: UIAbility) {
  console.info(`onAbilityCreateCallback, data: ${JSON.stringify(data)}`);
}

let monitor: abilityDelegatorRegistry.AbilityMonitor = {
  abilityName: 'abilityname',
  moduleName: "moduleName",
  onAbilityCreate: onAbilityCreateCallback
}

let abilityDelegator: abilityDelegatorRegistry.AbilityDelegator = abilityDelegatorRegistry.getAbilityDelegator();
abilityDelegator.addAbilityMonitor(monitor, (error: BusinessError) => {
  if (error) {
    console.error(`addAbilityMonitor fail, error: ${JSON.stringify(error)}`);
  }
});
```
