---
title: "@ohos.sendableResourceManager (Resource Manager)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendable-resource-manager
fileName: js-apis-sendable-resource-manager
lang: en
section: "Guides and API references > API references > Application Framework > Localization Kit > ArkTS APIs"
updated: "2026-12-02 11:55:38"
---
# @ohos.sendableResourceManager (Resource Manager)

This module provides the conversion between [Resource](#resource) and [SendableResource](#sendableresource) objects. SendableResource implements the [ISendable](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-sendable#isendable) interface and supports cross-thread transfer. After cross-thread transfer, a SendableResource object can be converted back to a Resource object and passed as a parameter to the [resource management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource-manager) APIs to obtain resources.

The initial APIs of this module are supported since API version 12. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { sendableResourceManager } from '@kit.LocalizationKit';
```

#### sendableResourceManager.resourceToSendableResource

resourceToSendableResource(resource: Resource): SendableResource

Converts a Resource object into a SendableResource object that can be transferred across threads.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Global.ResourceManager

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| resource | [Resource](#resource) | Yes | **Resource** object. |

**Return value**

| Type | Description |
| --- | --- |
| [SendableResource](#sendableresource) | **SendableResource** object after conversion. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Incorrect parameter types; 2.Parameter verification failed. |

**Example**

```
// Resource file path: src/main/resources/base/element/string.json
{
  "string": [
    {
      "name": "test",
      "value": "I'm a test string resource."
    }
  ]
}
```

```
import { sendableResourceManager } from '@kit.LocalizationKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
    let sendableResource: sendableResourceManager.SendableResource = sendableResourceManager.resourceToSendableResource($r('app.string.test'));
} catch (error) {
    let code = (error as BusinessError).code;
    let message = (error as BusinessError).message;
    console.error(`resourceToSendableResource failed, error code: ${code}, message: ${message}.`);
}
```

#### sendableResourceManager.sendableResourceToResource

sendableResourceToResource(resource: SendableResource): Resource

Converts a SendableResource object transferred across threads into a Resource object.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Global.ResourceManager

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| resource | [SendableResource](#sendableresource) | Yes | **SendableResource** object. |

**Return value**

| Type | Description |
| --- | --- |
| [Resource](#resource) | **Resource** object after conversion. |

**Error codes**

For details about the error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1.Incorrect parameter types; 2.Parameter verification failed. |

**Example**

```
// Resource file path: src/main/resources/base/element/string.json
{
  "string": [
    {
      "name": "test",
      "value": "I'm a test string resource."
    }
  ]
}
```

```
import { sendableResourceManager } from '@kit.LocalizationKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
    let resource: sendableResourceManager.Resource = sendableResourceManager.sendableResourceToResource(sendableResourceManager.resourceToSendableResource($r('app.string.test')));
} catch (error) {
    let code = (error as BusinessError).code;
    let message = (error as BusinessError).message;
    console.error(`sendableResourceToResource failed, error code: ${code}, message: ${message}.`);
}
```

#### Resource

type Resource = _Resource

Represents resource-related information, including the application bundle name, application module name, resource ID, resource type, and other resource parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Global.ResourceManager

| Type | Description |
| --- | --- |
| [_Resource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resource#resource-1) | Defines a **Resource** object. |

#### SendableResource

type SendableResource = _SendableResource

Represents sendable resource-related information transferred across threads, including the application bundle name, application module name, resource ID, resource type, and other resource parameters.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.Global.ResourceManager

| Type | Description |
| --- | --- |
| [_SendableResource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendableresource#sendableresource-1) | **SendableResource** object. |
