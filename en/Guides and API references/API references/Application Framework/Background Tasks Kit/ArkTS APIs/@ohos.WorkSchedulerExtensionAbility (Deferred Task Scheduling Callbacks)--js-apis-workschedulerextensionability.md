---
title: "@ohos.WorkSchedulerExtensionAbility (Deferred Task Scheduling Callbacks)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensionability
fileName: js-apis-workschedulerextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Background Tasks Kit > ArkTS APIs"
updated: "2026-12-02 11:55:38"
---
# @ohos.WorkSchedulerExtensionAbility (Deferred Task Scheduling Callbacks)

The **WorkSchedulerExtensionAbility** module provides callbacks for deferred task scheduling. You can override the APIs provided by this module. When a deferred task is triggered, the system calls back the application through the APIs and processes the task logic in the callback.

- The initial APIs of this module are supported since API version 9. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { WorkSchedulerExtensionAbility } from '@kit.BackgroundTasksKit';
```

#### Constraints

To ensure system security and stability and prevent **WorkSchedulerExtensionAbility** from abusing system resources, the system imposes certain restrictions. Importing the following modules is not supported:

[@ohos.resourceschedule.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager)

[@ohos.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundtaskmanager)

[@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera)

[@ohos.multimedia.audio (Audio Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio)

[@ohos.multimedia.media (Media)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media)

#### WorkSchedulerExtensionContext10+

type WorkSchedulerExtensionContext = _WorkSchedulerExtensionContext

**WorkSchedulerExtensionContext** represents the context of **WorkSchedulerExtensionAbility** and is inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

**System capability**: SystemCapability.ResourceSchedule.WorkScheduler

| Type | Description |
| --- | --- |
| [_WorkSchedulerExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensioncontext) | Context of the **WorkSchedulerExtension**. |

#### WorkSchedulerExtensionAbility

Provides callbacks to be invoked when the scheduling conditions are met or the scheduling ends, for example, [onWorkStart()](#onworkstart) or [onWorkStop()](#onworkstop) in **WorkSchedulerExtensionAbility**.

#### Properties

**System capability**: SystemCapability.ResourceSchedule.WorkScheduler

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context10+ | [WorkSchedulerExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensioncontext) | No | No | Context of the **WorkSchedulerExtension**. This context inherits from **ExtensionContext**. |

#### onWorkStart

onWorkStart(work: workScheduler.WorkInfo): void

Called when the system starts scheduling the deferred task.

**System capability**: SystemCapability.ResourceSchedule.WorkScheduler

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| work | [workScheduler.WorkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-workscheduler#workinfo) | Yes | Deferred task that starts. |

**Example**

```
import { workScheduler } from '@kit.BackgroundTasksKit';
import { WorkSchedulerExtensionAbility } from '@kit.BackgroundTasksKit';

export default class MyWorkSchedulerExtensionAbility extends WorkSchedulerExtensionAbility {
  onWorkStart(workInfo: workScheduler.WorkInfo) {
      console.info(`MyWorkSchedulerExtensionAbility onWorkStart, workId: ${workInfo.workId},
          bundleName: ${workInfo.bundleName}, abilityName: ${workInfo.abilityName}.`);
  }
}
```

#### onWorkStop

onWorkStop(work: workScheduler.WorkInfo): void

Called when the system stops scheduling the deferred task. This callback is triggered when the deferred task times out for 2 minutes or the [stopWork](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-workscheduler#workschedulerstopwork) API is called to cancel the task.

**System capability**: SystemCapability.ResourceSchedule.WorkScheduler

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| work | [workScheduler.WorkInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-workscheduler#workinfo) | Yes | Deferred task that stops. |

**Example**

```
import { workScheduler } from '@kit.BackgroundTasksKit';
import { WorkSchedulerExtensionAbility } from '@kit.BackgroundTasksKit';

export default class MyWorkSchedulerExtensionAbility extends WorkSchedulerExtensionAbility {
  onWorkStop(workInfo: workScheduler.WorkInfo) {
      console.info(`MyWorkSchedulerExtensionAbility onWorkStop, workId: ${workInfo.workId},
          bundleName: ${workInfo.bundleName}, abilityName: ${workInfo.abilityName}.`);
  }
}
```
