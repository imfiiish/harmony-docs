---
title: "@ohos.hiviewdfx.FaultLogExtensionContext (Delayed Fault Notification Context)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensioncontext
fileName: js-apis-hiviewdfx-faultlogextensioncontext
lang: en
section: "Guides and API references > API references > System > Debugging Tools > Performance Analysis Kit > ArkTS API"
updated: "2026-12-02 12:01:52"
---
# @ohos.hiviewdfx.FaultLogExtensionContext (Delayed Fault Notification Context)

FaultLogExtensionContext is the context of [FaultLogExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensionability) and inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext).

This module provides APIs for accessing resources of a specific [FaultLogExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensionability). An ExtensionAbility can use the context directly provided by ExtensionContext or that extended from ExtensionContext.

- The initial APIs of this module are supported since API version 21. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs of this module can be used only in the stage model.

#### How to Use

You can obtain a **FaultLogExtensionContext** object through a **FaultLogExtensionAbility** child class instance.

```
import { FaultLogExtensionAbility } from '@kit.PerformanceAnalysisKit';

export default class MyFaultLogExtension extends FaultLogExtensionAbility {
    onFaultReportReady() {
        let context = this.context; // Obtain FaultLogExtensionContext.
        console.info('cache dir is ' + context.cacheDir); // Access the members in the context.
    }
}
```

#### FaultLogExtensionContext

Represents the context of [FaultLogExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-faultlogextensionability).

**System capability**: SystemCapability.HiviewDFX.Hiview.FaultLogger
