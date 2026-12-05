---
title: "如何在Stage模型中创建后台任务"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-background-tasks-1
fileName: faqs-background-tasks-1
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 后台任务开发（Background Tasks）"
updated: "2026-10-27 03:20:21"
---
# 如何在Stage模型中创建后台任务

**问题现象**

在Stage模型中创建后台任务，可以使用系统提供的API，但第三方应用不支持调用ServiceExtensionAbility。建议使用其他系统接口或方法来实现后台任务。

**解决措施**

后台任务，包括短时任务、长时任务、延迟任务、代理提醒等，例如：在Stage模型中创建长时任务的步骤请参考长时任务[开发步骤](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/continuous-task#开发步骤)。

**参考链接**

[@ohos.resourceschedule.backgroundTaskManager (后台任务管理)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager)
