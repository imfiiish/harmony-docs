---
title: "@ohos.app.appstartup.StartupTask (AppStartup Task)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-appstartup-startuptask
fileName: js-apis-app-appstartup-startuptask
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:59:09"
---
# @ohos.app.appstartup.StartupTask (AppStartup Task)

The module provides capabilities related to startup tasks in [AppStartup](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-startup).

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { StartupTask } from '@kit.AbilityKit';
```

#### StartupTask

Provides capabilities related to startup tasks. It is decorated by [@Sendable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#sendable-decorator).

**Decorator**: @Sendable

#### onDependencyCompleted

onDependencyCompleted?(dependency: string, result: Object): void

Called when the dependent startup task is complete.

**System capability**: SystemCapability.Ability.AppStartup

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| dependency | string | Yes | Name of the dependent startup task. |
| result | Object | Yes | Execution result of [init](#init) of the dependent startup task. |

**Example**

```
import { StartupTask, common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Sendable
export default class StartupTask_001 extends StartupTask {
  constructor() {
    super();
  }

  async init(context: common.AbilityStageContext) {
    // ...
  }

  onDependencyCompleted(dependency: string, result: Object): void {
    hilog.info(0x0000, 'testTag', 'StartupTask_001 onDependencyCompleted, dependency: %{public}s, result: %{public}s',
      dependency, JSON.stringify(result));
    // ...
  }
}
```

#### init

init(context: AbilityStageContext): Promise<Object | void>

Called when all the dependent startup tasks are complete. You can initialize the startup task in this callback. This API uses a promise to return the result.

**System capability**: SystemCapability.Ability.AppStartup

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| context | [AbilityStageContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-abilitystagecontext) | Yes | Context environment of the [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<Object \| void> | Promise used to return the execution result. |

**Example**

```
import { StartupTask, common } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Sendable
export default class StartupTask_001 extends StartupTask {
  constructor() {
    super();
  }
  async init(context: common.AbilityStageContext) {
    hilog.info(0x0000, 'testTag', 'StartupTask_001 init.');
    // ...
    
    return "StartupTask_001";
  }

  onDependencyCompleted(dependency: string, result: Object): void {
    // ...
  }
}
```
