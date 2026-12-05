---
title: "CliToolEvent (CLI Tool Session Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-clitoolevent
fileName: js-apis-inner-application-clitoolevent
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:26"
---
# CliToolEvent (CLI Tool Session Event)

CliToolEvent describes the session event information generated during the running of a CLI tool process.

**Since:** 26.0.1

#### Modules to Import

```
import { common } from '@kit.AbilityKit';
```

#### CliToolEvent

Describes the session event information of the CLI tool process.

**Since:** 26.0.1

**System capability**: SystemCapability.Ability.AgentRuntime.Core

**Model restriction:** This API can be used only in the stage model.

| Name | Type | Read-only | Optional | Description |
| --- | --- | --- | --- | --- |
| toolEventType | [ToolEventType](#tooleventtype) | No | No | Type of the CLI tool event. |
| data | string | No | No | Data of the CLI tool event. |

#### ToolEventType

Enumerates the session event types of the CLI tool.

**Since:** 26.0.1

**System capability**: SystemCapability.Ability.AgentRuntime.Core

**Model restriction:** This API can be used only in the stage model.

| Name | Value | Description |
| --- | --- | --- |
| STDOUT | 'stdout' | Standard output event. |
| STDERR | 'stderr' | Standard error event. |
| EXIT | 'exit' | Process exit event. |
| ERROR | 'error' | Process error event. |
