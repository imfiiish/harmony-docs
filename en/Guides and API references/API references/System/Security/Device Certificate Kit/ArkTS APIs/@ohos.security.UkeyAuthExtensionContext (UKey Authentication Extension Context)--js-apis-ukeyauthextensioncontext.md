---
title: "@ohos.security.UkeyAuthExtensionContext (UKey Authentication Extension Context)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ukeyauthextensioncontext
fileName: js-apis-ukeyauthextensioncontext
lang: en
section: "Guides and API references > API references > System > Security > Device Certificate Kit > ArkTS APIs"
updated: "2026-12-02 12:01:41"
---
# @ohos.security.UkeyAuthExtensionContext (UKey Authentication Extension Context)

**UkeyAuthExtensionContext** is the context of [UkeyAuthExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ukeyauthextensionability), which inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext) and provides only the termination capability.

**Since:** 26.0.1

#### Modules to Import

```
import { UkeyAuthExtensionContext } from '@kit.DeviceCertificateKit';
```

#### UkeyAuthExtensionContext

Represents the context of **UkeyAuthExtensionAbility** and provides capabilities such as terminating **UkeyAuthExtensionAbility**.

**Since:** 26.0.1

**System capability**: SystemCapability.Security.CertificateManagerDialog

#### terminateSelf

terminateSelf(): Promise<void>

Destroys the **UkeyAuthExtensionAbility** that calls this API and closes the corresponding window. This API uses a promise to return the result.

**Since:** 26.0.1

**System capability**: SystemCapability.Security.CertificateManagerDialog

**Model restriction:** This API can be used only in the stage model.

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { UkeyAuthExtensionAbility } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class UkeyAuthExtension extends UkeyAuthExtensionAbility {
  onSessionCreate() {
    this.context.terminateSelf().then(() => {
      console.info('Succeeded in terminating UkeyAuthExtension.');
    }).catch((error: Error) => {
      let err = error as BusinessError;
      console.error(`Failed to terminate UkeyAuthExtension. Code: ${err.code}, message: ${err.message}`);
    });
  }
}
```

#### terminateSelfWithResult

terminateSelfWithResult(parameter: AbilityResult): Promise<void>

Destroys the **UkeyAuthExtensionAbility** that calls this API, closes the corresponding window, and returns the result to the caller of the **UkeyAuthExtensionAbility** (usually a system service). This API uses a promise to return the result asynchronously.

**Since:** 26.0.1

**System capability**: SystemCapability.Security.CertificateManagerDialog

**Model restriction:** This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| parameter | [AbilityResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-ability-abilityresult) | Yes | Information returned to the caller of the **UkeyAuthExtensionAbility**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { common } from '@kit.AbilityKit';
import { UkeyAuthExtensionAbility } from '@kit.DeviceCertificateKit';
import { BusinessError } from '@kit.BasicServicesKit';

export default class UkeyAuthExtension extends UkeyAuthExtensionAbility {
  onSessionCreate() {
    // Return the AbilityResult information to the caller. This is only an example.
    let abilityResult: common.AbilityResult = {
      resultCode: 0,
      want: undefined
    };
    this.context.terminateSelfWithResult(abilityResult).then(() => {
      console.info('Succeeded in terminating UkeyAuthExtension.');
    }).catch((error: Error) => {
      let err = error as BusinessError;
      console.error(`Failed to terminate UkeyAuthExtension. Code: ${err.code}, message: ${err.message}`);
    });
  }
}
```
