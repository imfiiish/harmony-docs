---
title: "@ohos.app.ability.ShareExtensionAbility (ExtensionAbility for Share Detail Page Integration)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-shareextensionability
fileName: js-apis-app-ability-shareextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:58:55"
---
# @ohos.app.ability.ShareExtensionAbility (ExtensionAbility for Share Detail Page Integration)

ShareExtensionAbility provides extended capabilities for integrating a share details page. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

By implementing ShareExtensionAbility, you can process content shared from other applications. For example, you could use ShareExtensionAbility to implement the text sharing feature. When a user initiates a share action in another application, your application will appear as an option in the system share panel. Upon selection, the system activates your application to process the content and display the share detail page.

For details about the inheritance relationship of each ability, see [Inheritance Relationship](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-ability#ability-inheritance-relationship).

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { ShareExtensionAbility } from '@kit.AbilityKit';
```

#### ShareExtensionAbility

ShareExtensionAbility provides extended capabilities for integrating share details pages. It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

This module allows you to create share detail pages that can receive shared content, and it places the application entry in the recommended applications area on the system share panel.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core
