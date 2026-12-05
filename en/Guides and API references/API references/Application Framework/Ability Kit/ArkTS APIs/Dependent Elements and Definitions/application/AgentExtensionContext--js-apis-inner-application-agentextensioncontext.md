---
title: "AgentExtensionContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agentextensioncontext
fileName: js-apis-inner-application-agentextensioncontext
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Dependent Elements and Definitions > application"
updated: "2026-12-02 12:00:06"
---
# AgentExtensionContext

The AgentExtensionContext module is the context environment of [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) and inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

AgentExtensionContext provides developers with the capability to access the [AgentCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agentcard) information configured for the agent of the current [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability).

- The initial APIs of this module are supported since API version 24. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.
- In the examples in this document, this.context is used to obtain AgentExtensionContext, where this represents an instance inherited from AgentExtensionAbility.

#### Modules to Import

```
import { common } from '@kit.AbilityKit';
```

#### AgentExtensionContext

#### Attributes

**Atomic service API:** This API can be used in atomic services since API version 24.

**System capability:** SystemCapability.Ability.AgentRuntime.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| agentCard | [AgentCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agentcard) | No | No | Information about the [AgentCard](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-agentcard#agentcard-1) configured for the current [AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) agent. |

**Example**

```
import { AgentExtensionAbility, common } from '@kit.AbilityKit';

export default class AgentExtension extends AgentExtensionAbility {
  onCreate(): void {
    let tmpContext: common.AgentExtensionContext = this.context; // Obtain the AgentExtensionContext.
    console.info(`agentCard info data: ${JSON.stringify(tmpContext.agentCard)}.`);
  }
}
```
