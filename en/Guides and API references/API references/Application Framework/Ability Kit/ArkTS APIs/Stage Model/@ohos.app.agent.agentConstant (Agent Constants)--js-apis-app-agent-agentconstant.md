---
title: "@ohos.app.agent.agentConstant (Agent Constants)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentconstant
fileName: js-apis-app-agent-agentconstant
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:59:09"
---
# @ohos.app.agent.agentConstant (Agent Constants)

This module provides constants related to Agent.

**Since**: 26.0.0

#### Modules to Import

```
import { agentConstant } from '@kit.AbilityKit';
```

#### agentConstant.AgentCardType

Enumerates the types of Agent cards.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This enum can be used in atomic services since API version 26.0.0.

**System capability**: SystemCapability.Ability.AgentRuntime.Core

| Name | Value | Description |
| --- | --- | --- |
| APP | 0 | App-type Agent card, applicable to traditional installed apps. The Agent capability is installed and uninstalled together with the app, and can be used only after the user proactively installs the app. |
| ATOMIC_SERVICE | 1 | Atomic-service-type Agent card, applicable to installation-free atomic services. The Agent capability can be used on demand without pre-installation, supporting quick experience and sharing. |
