---
title: "AbilityRunningInfo"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilityrunninginfo
fileName: js-apis-inner-application-abilityrunninginfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 11:59:22"
---
# AbilityRunningInfo

AbilityRunningInfo is a struct that records the running information and state of an ability. It is obtained through [getAbilityRunningInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitymanager#abilitymanagergetabilityrunninginfos14).

The initial APIs of this module are supported since API version 14. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { abilityManager } from '@kit.AbilityKit';
```

#### AbilityRunningInfo

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ability | [ElementName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager-elementname) | No | No | Element name of the ability. |
| pid | number | No | No | Process ID. |
| uid | number | No | No | UID of the application. |
| processName | string | No | No | Process name. |
| startTime | number | No | No | Ability start time. |
| abilityState | [abilityManager.AbilityState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitymanager#abilitystate14) | No | No | Ability state. |

**Example**

```
import { abilityManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  abilityManager.getAbilityRunningInfos()
    .then((data: abilityManager.AbilityRunningInfo[]) => {
      for (let i = 0; i < data.length; i++) {
        let abilityInfo = data[i];
        console.info(`getAbilityRunningInfos success, data: ${JSON.stringify(abilityInfo)}`);
      }
    })
    .catch((error: BusinessError) => {
      console.error(`getAbilityRunningInfos fail, error code: ${JSON.stringify(error.code)}, error msg: ${JSON.stringify(error.message)}`);
    });
} catch (err) {
  let code = (err as BusinessError).code;
  let msg = (err as BusinessError).message;
  console.error(`getAbilityRunningInfos fail, error code: ${JSON.stringify(code)}, error msg: ${JSON.stringify(msg)}`);
}
```
