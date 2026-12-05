---
title: "WorkSchedulerExtensionContext (Work Scheduler Callback Context)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-workschedulerextensioncontext
fileName: js-apis-workschedulerextensioncontext
lang: en
section: "Guides and API references > API references > Application Framework > Background Tasks Kit > ArkTS APIs > Application"
updated: "2026-12-02 11:56:20"
---
# WorkSchedulerExtensionContext (Work Scheduler Callback Context)

The **WorkSchedulerExtensionContext** module, inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext), provides a context environment for the **WorkSchedulerExtensionAbility**.

This module provides APIs for accessing the resources of a **WorkSchedulerExtensionAbility**.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### How to Use

Obtain the context through a **WorkSchedulerExtensionAbility** child class instance.

```
import { WorkSchedulerExtensionAbility, workScheduler } from '@kit.BackgroundTasksKit';

class MyWorkSchedulerExtensionAbility extends WorkSchedulerExtensionAbility {
    onWorkStart(workInfo: workScheduler.WorkInfo) {
        let WorkSchedulerExtensionContext = this.context; // Obtain the WorkSchedulerExtensionContext.
    }
}
```

#### WorkSchedulerExtensionContext

Provides a context environment for the **WorkSchedulerExtensionAbility**.

**System capability**: SystemCapability.ResourceSchedule.WorkScheduler

**Model restriction**: This API can be used only in the stage model.
