---
title: "@ohos.app.appstartup.StartupTask (启动框架任务)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-appstartup-startuptask
fileName: js-apis-app-appstartup-startuptask
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > Stage模型能力的接口"
updated: "2026-11-30 07:22:38"
---
# @ohos.app.appstartup.StartupTask (启动框架任务)

本模块提供[应用启动框架](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-startup)任务的相关能力。

本模块首批接口从API version 12开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。

本模块接口仅可在Stage模型下使用。

#### 导入模块

```
import { StartupTask } from '@kit.AbilityKit';
```

#### StartupTask

该类提供启动任务的相关能力，使用[@Sendable装饰器](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/arkts-sendable#sendable装饰器)装饰。

**装饰器类型**：@Sendable

#### onDependencyCompleted

onDependencyCompleted?(dependency: string, result: Object): void

当依赖的启动任务执行完成时回调该方法，开发者可在该方法中处理依赖任务的执行结果。

每当一个依赖任务完成时触发一次。该方法在[init](#init)方法之前被调用，可用于处理单个依赖任务的执行结果。init方法则在所有依赖任务都完成后被调用一次。

**系统能力**：SystemCapability.Ability.AppStartup

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| dependency | string | 是 | 依赖的启动任务名称。 |
| result | Object | 是 | 依赖的启动任务[init](#init)返回的执行结果。 |

**示例：**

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

当所有依赖的启动任务都执行完成后，该方法将会被调用。开发者可以在该回调中执行该启动任务的初始化操作。使用Promise异步回调。

**系统能力**：SystemCapability.Ability.AppStartup

**参数：**

| 参数名 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| context | [AbilityStageContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-abilitystagecontext) | 是 | [AbilityStage](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-abilitystage)的上下文环境 |

**返回值：**

| 类型 | 说明 |
| --- | --- |
| Promise<Object \| void> | Promise对象，返回启动任务执行结果对象。 |

**示例：**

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
    
    return 'StartupTask_001';
  }

  onDependencyCompleted(dependency: string, result: Object): void {
    // ...
  }
}
```
