---
title: "@ohos.app.ability.ActionExtensionAbility (ExtensionAbility for Custom Actions)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-actionextensionability
fileName: js-apis-app-ability-actionextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:57:10"
---
# @ohos.app.ability.ActionExtensionAbility (ExtensionAbility for Custom Actions)

The ActionExtensionAbility module provides a template for you to implement custom actions. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

By implementing ActionExtensionAbility, you can provide content viewing and processing functionalities for other applications. For example, you can use ActionExtensionAbility to implement a text translation feature. Other applications can then call this ActionExtensionAbility to process content that requires translation and obtain the translated result.

For details about the inheritance relationship of each ability, see [Inheritance Relationship](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#ability-inheritance-relationship).

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { ActionExtensionAbility } from '@kit.AbilityKit';
```

#### ActionExtensionAbility

The ActionExtensionAbility module provides a template for you to implement custom actions. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

ActionExtensionAbility is mainly designed to handle content viewing and interaction within the host application. For example, you can add a bookmark, translate the selected text into another language, or edit an image on the current page.

**System capability**: SystemCapability.Ability.AbilityRuntime.AbilityCore
