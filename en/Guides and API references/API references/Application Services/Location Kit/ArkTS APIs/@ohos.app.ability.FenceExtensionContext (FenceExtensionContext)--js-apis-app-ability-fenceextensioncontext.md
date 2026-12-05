---
title: "@ohos.app.ability.FenceExtensionContext (FenceExtensionContext)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-fenceextensioncontext
fileName: js-apis-app-ability-fenceextensioncontext
lang: en
section: "Guides and API references > API references > Application Services > Location Kit > ArkTS APIs"
updated: "2026-12-02 11:55:00"
---
# @ohos.app.ability.FenceExtensionContext (FenceExtensionContext)

The **FenceExtensionContext** class defines the context for **FenceExtensionAbility** objects. Inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext), this class provides the configuration information of **FenceExtensionAbility** objects and the API for starting them.

The initial APIs of this module are supported since API version 14. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { FenceExtensionContext } from '@kit.LocationKit';
```

#### How to Use

Before using **FenceExtensionContext**, you must first obtain a **FenceExtensionAbility** instance.

```
import { FenceExtensionAbility, FenceExtensionContext } from '@kit.LocationKit';

class MyFenceExtensionAbility extends FenceExtensionAbility {
  onCreate() {
    let fenceExtensionContext: FenceExtensionContext = this.context;
  }
}
```
