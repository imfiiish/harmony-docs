---
title: "ChildProcessInformation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-childprocessrunninginfo
fileName: js-apis-inner-application-childprocessrunninginfo
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:18"
---
# ChildProcessInformation

ChildProcessInformation defines the information about a child process, including the PID of the child process, the PID of the parent process, and the name of the child process. It can be obtained through [getChildProcessInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-childprocessmanager) and [getUIAbilityChildProcessInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-applicationcontext).

**Since**: 26.0.1

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

#### Modules to Import

```
import { childProcessManager } from '@kit.AbilityKit';
```

#### Properties

**Since**: 26.0.1

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| pid | number | No | No | PID of the child process. |
| parentPid | number | No | No | PID of the parent process of the child process. |
| processName | string | No | No | Name of the child process. |
