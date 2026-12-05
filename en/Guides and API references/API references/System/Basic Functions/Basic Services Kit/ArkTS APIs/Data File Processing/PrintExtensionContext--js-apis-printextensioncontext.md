---
title: "PrintExtensionContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-printextensioncontext
fileName: js-apis-printextensioncontext
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > Data File Processing"
updated: "2026-12-02 12:02:19"
---
# PrintExtensionContext

**PrintExtensionContext** represents the context of **PrintExtensionAbility** and inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

**PrintExtensionContext** can be directly used as the context of **PrintExtensionAbility** to obtain and manage print-related resources in print extension development scenarios, so as to complete operations related to print tasks. For details about the design logic and accessible resources of **PrintExtensionContext**, see [PrintExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-printextensionability) and [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

- The APIs of this module can be used only in the stage model.
- Since: 26.0.0

#### Modules to Import

```
import { PrintExtensionAbility } from '@kit.BasicServicesKit';
```

#### How to Use

Obtain the **PrintExtensionContext** through a **PrintExtensionAbility** subclass instance.

```
import { PrintExtensionAbility } from '@kit.BasicServicesKit';
import { Want } from '@kit.AbilityKit';

export default class PrintExtension extends PrintExtensionAbility {

  onCreate(want: Want) {
    let context = this.context; // Obtain the PrintExtensionContext. You can then access print-related resources through context.
  }
}
```
