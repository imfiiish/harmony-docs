---
title: "AbilityStageMonitor"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystagemonitor
fileName: js-apis-inner-application-abilitystagemonitor
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 11:59:49"
---
# AbilityStageMonitor

The module provides the capability to listen for a specified [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage) object. You can use AbilityStageMonitor as an input parameter of [abilityDelegator.waitAbilityStageMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#waitabilitystagemonitor) to register a listener.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### AbilityStageMonitor

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| moduleName | string | No | No | Module name of the AbilityStage object. |
| srcEntrance | string | No | No | Source path of the AbilityStage object. |

**Example**

```
import { abilityDelegatorRegistry } from '@kit.TestKit';

let monitor: abilityDelegatorRegistry.AbilityStageMonitor = {
  moduleName: 'feature_as1',
  srcEntrance: './ets/Application/MyAbilityStage.ts',
}

let abilityDelegator = abilityDelegatorRegistry.getAbilityDelegator();
abilityDelegator.waitAbilityStageMonitor(monitor, (error, data) => {
  if (error) {
    console.error(`waitAbilityStageMonitor fail, error: ${JSON.stringify(error)}`);
  } else {
    console.info(`waitAbilityStageMonitor success, data: ${JSON.stringify(data)}`);
  }
});
```
