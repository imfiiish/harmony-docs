---
title: "@ohos.app.ability.AgentUIExtensionAbility (UI-Enabled Agent Extension Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-agent-agentuiextensionability
fileName: js-apis-agent-agentuiextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:59:09"
---
# @ohos.app.ability.AgentUIExtensionAbility (UI-Enabled Agent Extension Component)

AgentUIExtensionAbility inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability) and provides developers with the capability to display the on-device Agent UI.

[AgentExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-agent-agentextensionability) provides the agent extension capability. AgentUIExtensionAbility must run in the same process as AgentExtensionAbility and does not support running independently.

For details about the inheritance relationships of various abilities, see [Inheritance Relationship](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#ability-inheritance-relationship).

The initial APIs of this module are supported since API version 24. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

The APIs of this module are not supported in [HAR](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/har-package) packages.

#### Constraints

- A caller can start a maximum of five AgentUIExtensionAbility instances from the same provider at the same time.
- Neither the windows nor the ArkUI components in AgentUIExtensionAbility are allowed to create subwindows, nor are they supported for display in subwindows.

#### Modules to Import

```
import { AgentUIExtensionAbility } from '@kit.AbilityKit';
```

#### AgentUIExtensionAbility

AgentUIExtensionAbility inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability) and provides developers with the capability to display on-device Agent UI. For example, when an Agent developer wants to display the result returned by the Agent in another app, they can integrate AgentUIExtensionAbility to provide the capability of displaying an embedded pop-up window.

**System capability:** SystemCapability.Ability.AgentRuntime.Core
