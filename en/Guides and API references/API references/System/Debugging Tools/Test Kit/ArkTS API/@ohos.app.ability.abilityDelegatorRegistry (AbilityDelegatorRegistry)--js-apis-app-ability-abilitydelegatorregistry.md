---
title: "@ohos.app.ability.abilityDelegatorRegistry (AbilityDelegatorRegistry)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitydelegatorregistry
fileName: js-apis-app-ability-abilitydelegatorregistry
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Test Kit > ArkTS API"
updated: "2026-12-02 12:01:01"
---
# @ohos.app.ability.abilityDelegatorRegistry (AbilityDelegatorRegistry)

**AbilityDelegatorRegistry**, a module of the automatic test framework, is used to obtain [AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) and [AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) objects. With this module, you can use the [AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) object to add an [AbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitymonitor#abilitymonitor-1) object to monitor the lifecycle state changes of a specified ability. In addition, you can use the [AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) object to read the current test parameters.

The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in [JsUnit User Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/unittest-guidelines).

#### Modules to Import

```
import { abilityDelegatorRegistry } from '@kit.TestKit';
```

#### AbilityLifecycleState

Enumerates the lifecycle states of an Ability. It can be used with the [getAbilityState](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#getabilitystate) method of [AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) to return the lifecycle state of the corresponding Ability.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability:** SystemCapability.Ability.AbilityRuntime.Core

| Name | Value | Description |
| --- | --- | --- |
| UNINITIALIZED | 0 | The ability is in an invalid state. |
| CREATE | 1 | The ability is created. |
| FOREGROUND | 2 | The ability is running in the foreground. |
| BACKGROUND | 3 | The ability is running in the background. |
| DESTROY | 4 | The ability is destroyed. |

#### abilityDelegatorRegistry.getAbilityDelegator

getAbilityDelegator(): AbilityDelegator

Obtains an [AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) object. This object can be used to schedule the test framework and perform related test functions.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Return value**

| Type | Description |
| --- | --- |
| [AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) | **AbilityDelegator** object used to schedule the functionalities of the test framework. |

**Example**

```
import { abilityDelegatorRegistry } from '@kit.TestKit';
import { Want } from '@kit.AbilityKit';
import { BusinessError } from '@kit.BasicServicesKit';

// Obtain the AbilityDelegator object of the application.
let abilityDelegator = abilityDelegatorRegistry.getAbilityDelegator();
// Construct the Want parameter to specify the target Ability.
let want: Want = {
  bundleName: 'com.example.myapplication',
  abilityName: 'EntryAbility'
};

// Start the specified Ability.
abilityDelegator.startAbility(want, (err: BusinessError) => {
  if (err) {
    console.error(`Failed start ability. code: ${err.code}, message: ${err.message}`);
  } else {
    console.info('Success start ability.');
  }
});
```

#### abilityDelegatorRegistry.getArguments

getArguments(): AbilityDelegatorArgs

Obtains an [AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) object.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Return value**

| Type | Description |
| --- | --- |
| [AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) | [AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) object, which can be used to obtain test parameters. |

**Example**

```
import { abilityDelegatorRegistry } from '@kit.TestKit';

// Obtain the unit test parameter AbilityDelegatorArgs object.
let args = abilityDelegatorRegistry.getArguments();
// Print the test parameter information.
console.info(`getArguments bundleName: ${args.bundleName}`);
console.info(`getArguments parameters: ${JSON.stringify(args.parameters)}`);
console.info(`getArguments testCaseNames: ${args.testCaseNames}`);
console.info(`getArguments testRunnerClassName: ${args.testRunnerClassName}`);
```

#### AbilityDelegator

type AbilityDelegator = _AbilityDelegator

Provides the capability of listening for and managing the lifecycle changes of [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) instances through [AbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitymonitor) instances. For example, you can obtain the current state of a UIAbility (for example, whether the UIAbility has been created or is in the foreground), obtain the UIAbility that currently has the focus, wait for the UIAbility to enter a lifecycle node (for example, the **onForeground** state), start a specified UIAbility, and set the timeout mechanism.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityDelegator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator) | The **AbilityDelegator** module. |

#### AbilityDelegatorArgs

type AbilityDelegatorArgs = _AbilityDelegatorArgs

Provides the capability of obtaining an **AbilityDelegatorArgs** object during the execution of test cases.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityDelegatorArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegatorargs) | The **AbilityDelegatorArgs** module. |

#### AbilityMonitor

type AbilityMonitor = _AbilityMonitor

Serves as an input parameter of [addAbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#addabilitymonitor) to listen for lifecycle changes of a UIAbility.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitymonitor) | The **AbilityMonitor** module. |

#### ShellCmdResult

type ShellCmdResult = _ShellCmdResult

Provides the shell command execution result. It can be used to execute shell commands and obtain the execution result, including the return code and standard output, during automated testing.

**Atomic service API**: This API can be used in atomic services since API version 11.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_ShellCmdResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-shellcmdresult) | The **ShellCmdResult** module. |

#### AbilityStageMonitor14+

type AbilityStageMonitor = _AbilityStageMonitor

Provides the capability of listening for a specified [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage) object. You can use **AbilityStageMonitor** as an input parameter of [abilityDelegator.waitAbilityStageMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitydelegator#waitabilitystagemonitor) to register a listener.

**Atomic service API**: This API can be used in atomic services since API version 14.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Type | Description |
| --- | --- |
| [_AbilityStageMonitor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystagemonitor) | The **AbilityStageMonitor** module. |
