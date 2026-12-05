---
title: "WorkSchedulerExtensionContext (延迟任务调度回调上下文)"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-workschedulerextensioncontext
fileName: js-apis-workschedulerextensioncontext
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Background Tasks Kit（后台任务开发服务） > ArkTS API > application"
updated: "2026-11-30 07:18:50"
---
# WorkSchedulerExtensionContext (延迟任务调度回调上下文)

WorkSchedulerExtensionContext是WorkSchedulerExtensionAbility的上下文环境，继承自[ExtensionContext](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-extensioncontext)。

WorkSchedulerExtensionContext可直接作为WorkSchedulerExtension的上下文环境，提供允许访问特定于WorkSchedulerExtensionAbility的资源的能力。

- 本模块首批接口从API version 10开始支持。后续版本的新增接口，采用上角标单独标记接口的起始版本。
- 本模块接口仅可在Stage模型下使用。

#### 使用说明

通过WorkSchedulerExtensionAbility子类实例来获取。

```
import { WorkSchedulerExtensionAbility, workScheduler } from '@kit.BackgroundTasksKit';

class MyWorkSchedulerExtensionAbility extends WorkSchedulerExtensionAbility {
    onWorkStart(workInfo: workScheduler.WorkInfo) {
        let WorkSchedulerExtensionContext = this.context; // 获取WorkSchedulerExtensionContext
    }
}
```

#### WorkSchedulerExtensionContext

WorkSchedulerExtensionContext是WorkSchedulerExtensionAbility的上下文环境。

**系统能力：** SystemCapability.ResourceSchedule.WorkScheduler

**模型约束：** 本模块接口仅可在Stage模型下使用。
