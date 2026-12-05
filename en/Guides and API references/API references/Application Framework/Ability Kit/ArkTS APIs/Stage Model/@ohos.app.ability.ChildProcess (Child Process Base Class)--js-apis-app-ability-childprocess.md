---
title: "@ohos.app.ability.ChildProcess (Child Process Base Class)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocess
fileName: js-apis-app-ability-childprocess
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:58:13"
---
# @ohos.app.ability.ChildProcess (Child Process Base Class)

ChildProcess is the base class for you to customize child processes. When starting a child process through [childProcessManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocessmanager), you must inherit this class and override the entrypoint method.

The initial APIs of this module are supported since API version 11. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { ChildProcess } from '@kit.AbilityKit';
```

#### ChildProcess.onStart

onStart(args?: ChildProcessArgs): void

Entrypoint method of the child process. This callback is triggered when the child process is started through [childProcessManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocessmanager).

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| args12+ | [ChildProcessArgs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocessargs) | No | Parameters transferred to the child process. |

**Example**

```
import { ChildProcess, ChildProcessArgs } from '@kit.AbilityKit';

export default class DemoProcess extends ChildProcess {

  onStart(args?: ChildProcessArgs) {
    let entryParams = args?.entryParams;
    let fd = args?.fds?.key1;
    // ..
  }
}
```
