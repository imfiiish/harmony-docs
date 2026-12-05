---
title: "@ohos.app.ability.abilityManager (Ability Information Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitymanager
fileName: js-apis-app-ability-abilitymanager
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Both Models (Recommended)"
updated: "2026-12-02 11:56:40"
---
# @ohos.app.ability.abilityManager (Ability Information Management)

The AbilityManager module provides APIs for obtaining ability information and running status information.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { abilityManager } from '@kit.AbilityKit';
```

#### AbilityState14+

Enumerates the ability states. This enum can be used together with [AbilityRunningInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilityrunninginfo) to return the ability state.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Value | Description |
| --- | --- | --- |
| INITIAL | 0 | The ability is in the initial state. |
| FOCUS | 2 | The ability has the focus. |
| FOREGROUND | 9 | The ability is in the foreground state. |
| BACKGROUND | 10 | The ability is in the background state. |
| FOREGROUNDING | 11 | The ability is in the state of being switched to the foreground. |
| BACKGROUNDING | 12 | The ability is in the state of being switched to the background. |

#### abilityManager.getAbilityRunningInfos14+

getAbilityRunningInfos(): Promise<Array<AbilityRunningInfo>>

Obtains the UIAbility running information. This API uses a promise to return the result.

If the application has requested the ohos.permission.GET_RUNNING_INFO permission, it can obtain the UIAbility running information of all applications; otherwise, it can obtain the UIAbility running information of the current application.

**Required permissions**: ohos.permission.GET_RUNNING_INFO

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Return value**

| Type | Description |
| --- | --- |
| Promise<Array<[AbilityRunningInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilityrunninginfo)>> | Promise used to return the UIAbility running information. You can perform error handling or other custom processing. |

**Error codes**

For details about the error codes, see [Ability Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ability).

| ID | Error Message |
| --- | --- |
| 16000050 | Internal error. |

**Example**

```
import { abilityManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  abilityManager.getAbilityRunningInfos()
    .then((data: abilityManager.AbilityRunningInfo[]) => {
      console.info(`getAbilityRunningInfos success, data: ${JSON.stringify(data)}`);
    })
    .catch((error: BusinessError) => {
      console.error(`getAbilityRunningInfos fail, error code: ${JSON.stringify(error.code)}, error msg: ${JSON.stringify(error.message)}`);
    })
} catch (e) {
  let code = (e as BusinessError).code;
  let msg = (e as BusinessError).message;
  console.error(`getAbilityRunningInfos fail, error code: ${JSON.stringify(code)}, error msg: ${JSON.stringify(msg)}`);
}
```

#### abilityManager.restartSelfAtomicService20+

restartSelfAtomicService(context: Context): void

Restarts the current atomic service.

- Currently, atomic services can be started only in an independent window.
- If you call this API, [ApplicationContext.restartApp()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextrestartapp12), or [UIAbilityContext.restartApp()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#restartapp22) within 3 seconds after a successful call to this API, the system returns error code 16000064.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Atomic service API**: This API can be used in atomic services since API version 20.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) | Yes | Context of the ability. Note: Currently, only [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) is supported. |

**Error codes**

For details about the error codes, see [Ability Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-ability).

| ID | Error Message |
| --- | --- |
| 16000050 | Internal error. Possible causes: 1. Connect to system service failed; 2.Send restart message to system service failed; 3.System service failed to communicate with dependency module. |
| 16000053 | The ability is not on the top of the UI. |
| 16000064 | Restart too frequently. Try again at least 3s later. |
| 16000086 | The context is not UIAbilityContext. |
| 16000090 | The caller is not an atomic service. |

**Example**

```
import { AbilityConstant, EmbeddableUIAbility, Want, abilityManager } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class EntryAbility extends EmbeddableUIAbility {
  onCreate(want: Want, launchParam: AbilityConstant.LaunchParam): void {
    try {
      abilityManager.restartSelfAtomicService(this.context);
    } catch (e) {
      console.error(`restartSelfAtomicService error: ${JSON.stringify(e as BusinessError)}`);
    }
  }
}
```

#### abilityManager.isEmbeddedUIExtensionSupported

isEmbeddedUIExtensionSupported(): boolean

Checks whether [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/embeddeduiextensionability) can be used on the current device.

**Since**: 26.0.0

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Return value**

| Type | Description |
| --- | --- |
| boolean | Whether the current device supports [EmbeddedUIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/embeddeduiextensionability). The value **true** indicates that the current device supports it, and **false** indicates the opposite. |

**Example**

```
import { abilityManager, UIAbility } from '@kit.AbilityKit';

export default class EntryAbility extends UIAbility {
  onForeground() {
    let isSupported: boolean = abilityManager.isEmbeddedUIExtensionSupported();
    console.info(`isEmbeddedUIExtensionSupported is ${isSupported}`);
  }
}
```

#### AbilityRunningInfo14+

type AbilityRunningInfo = _AbilityRunningInfo

Defines the level-2 module AbilityRunningInfo.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityRunningInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilityrunninginfo) | AbilityRunningInfo, a level-2 module that provides the information and state related to an ability. |

#### AbilityStateData14+

type AbilityStateData = _AbilityStateData.default

Defines the level-2 module AbilityStateData.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityStateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystatedata).default | Second-level module of AbilityStateData, which provides Ability state information. |
