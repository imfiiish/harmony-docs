---
title: "ChildProcessInformation"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-childprocessrunninginfo
fileName: js-apis-inner-application-childprocessrunninginfo
lang: cn
section: "指南与API参考 > API参考 > 应用框架 > Ability Kit（程序框架服务） > ArkTS API > 接口依赖的元素及定义 > application"
updated: "2026-11-30 07:24:10"
---
# ChildProcessInformation

ChildProcessInformation定义子进程信息，包括子进程的PID、父进程PID及子进程名称等，可以通过[getChildProcessInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-app-ability-childprocessmanager#childprocessmanagergetchildprocessinfos)、[getUIAbilityChildProcessInfos](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-inner-application-applicationcontext#applicationcontextgetuiabilitychildprocessinfos)方法获取。

**起始版本**：26.0.1

**模型约束**：此接口仅可在Stage模型下使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.Core

#### 导入模块

```
import { childProcessManager } from '@kit.AbilityKit';
```

#### 属性

**起始版本**：26.0.1

**模型约束**：此接口仅可在Stage模型下使用。

**系统能力**：SystemCapability.Ability.AbilityRuntime.Core

| 名称 | 类型 | 只读 | 可选 | 说明 |
| --- | --- | --- | --- | --- |
| pid | number | 否 | 否 | 子进程的PID。 |
| parentPid | number | 否 | 否 | 子进程的父进程PID。 |
| processName | string | 否 | 否 | 子进程的进程名。 |
