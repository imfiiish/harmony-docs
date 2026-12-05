---
title: "@ohos.app.ability.EmbeddedUIExtensionAbility (ExtensionAbility for Cross-Process UI Embedding)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-embeddeduiextensionability
fileName: js-apis-app-ability-embeddeduiextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:58:43"
---
# @ohos.app.ability.EmbeddedUIExtensionAbility (ExtensionAbility for Cross-Process UI Embedding)

EmbeddedUIExtensionAbility is a component that enables cross-process UI embedding. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

You can implement this class to add cross-process UI embedding capabilities to your applications. A typical use case is embedding a UI, provided by the application's own EmbeddedUIExtensionAbility, into a [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiability) page using an [EmbeddedComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-embedded-component).

For details about the inheritance relationship of each ability, see [Inheritance Relationship](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#ability-inheritance-relationship).

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { EmbeddedUIExtensionAbility } from '@kit.AbilityKit';
```

#### EmbeddedUIExtensionAbility

EmbeddedUIExtensionAbility is a component that enables cross-process UI embedding. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

Currently, an EmbeddedUIExtensionAbility instance can be started only by a UIAbility that belongs to the same application.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device behavior differences**: This API can be properly called on PCs/2-in-1 devices and tablets. It is unavailable on other devices.
