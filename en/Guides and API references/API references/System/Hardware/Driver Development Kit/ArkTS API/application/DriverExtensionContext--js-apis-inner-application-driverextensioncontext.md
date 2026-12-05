---
title: "DriverExtensionContext"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-driverextensioncontext
fileName: js-apis-inner-application-driverextensioncontext
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > ArkTS API > application"
updated: "2026-12-02 12:02:17"
---
# DriverExtensionContext

The **DriverExtensionContext** module provides the context of **DriverExtensionAbility**. It inherits from **ExtensionContext**.

The **DriverExtensionContext** module provides the operations that need to be actively initiated in the **DriverExtensionAbility** implementation.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { DriverExtensionAbility, DriverExtensionContext } from '@kit.DriverDevelopmentKit';
```

#### How to Use

Before using **DriverExtensionContext**, you need to obtain it through a **DriverExtensionAbility** child class instance.

```
  let context: DriverExtensionContext | undefined;
  class EntryAbility extends DriverExtensionAbility {
    onInit() {
      context = this.context; // Obtain DriverExtensionContext.
    }
  }
```

#### DriverExtensionContext.updateDriverState

updateDriverState(): void

Updates the driver state. This interface is reserved and does not provide specific functionality currently.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Example**

```
// The current code implementation depends on the code implementation in the previous section.
if (context !== undefined) {
  context.updateDriverState();
}
```
