---
title: "@ohos.app.ability.AppServiceExtensionAbility (ExtensionAbility for Application Background Services)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appserviceextensionability
fileName: js-apis-app-ability-appserviceextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Ability Kit > ArkTS APIs > Stage Model"
updated: "2026-12-02 11:57:50"
---
# @ohos.app.ability.AppServiceExtensionAbility (ExtensionAbility for Application Background Services)

The AppServiceExtensionAbility module provides extended capabilities for background services, including lifecycle callbacks for creating, destroying, connecting, and disconnecting background services.

The initial APIs of this module are supported since API version 20. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Constraints

- Currently, only PC/2-in-1 devices are supported.
- To integrate an AppServiceExtensionAbility, applications must request the ACL permission (ohos.permission.SUPPORT_APP_SERVICE_EXTENSION). Currently, the ACL permission is available only to common enterprise applications. For details about how to apply for the permission, see Declaring Permissions.
- To ensure system security and stability and prevent AppServiceExtensionAbility from abusing system resources, the system manages its capabilities and does not support referencing the @ohos.window (Window) module.

#### Lifecycle

The AppServiceExtensionAbility provides the following lifecycle callbacks: [onCreate()](#oncreate), [onRequest()](#onrequest), [onConnect()](#onconnect), [onDisconnect()](#ondisconnect), and [onDestroy()](#ondestroy). You can override the callback methods as required. The following figure shows the AppServiceExtensionAbility lifecycle.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/txOn_A7sQRCi0JoZQsMrpg/en-us_image_0000002800110822.png?HW-CC-KV=V1&HW-CC-Date=20261205T130512Z&HW-CC-Expire=31536000000&HW-CC-Sign=D30263DE08C6A7CED7377B3BD93DCA9ED8B58D53DF17E992F25F384019F96F16)

- **onCreate**
  Called when an AppServiceExtensionAbility instance is created.
- **onDestroy**
  Called when an AppServiceExtensionAbility instance is destroyed.
- **onRequest**
  Called when an AppServiceExtensionAbility instance is started by calling [startAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startappserviceextensionability20).
- **onConnect**
  Called when an AppServiceExtensionAbility instance is connected by calling [connectAppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectappserviceextensionability20).
- **onDisconnect**
  Called when all connections to an AppServiceExtensionAbility instance are interrupted.

#### Modules to Import

```
import { AppServiceExtensionAbility } from '@kit.AbilityKit';
```

#### AppServiceExtensionAbility

The AppServiceExtensionAbility module provides extended capabilities for background services, including lifecycle callbacks for creating, destroying, connecting, and disconnecting background services.

#### Properties

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This attribute can be called normally only on PC/2-in-1 devices and does not take effect on other devices.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [AppServiceExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-appserviceextensioncontext) | No | No | Context environment for an AppServiceExtensionAbility. This context inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onCreate

onCreate(want: Want): void

When an AppServiceExtensionAbility instance is created, the system triggers this callback. Applications can perform business logic initialization operations in this API, such as registering common event listeners.

If an AppServiceExtensionAbility instance has already been created, the **onCreate()** callback is not invoked again when the instance is started or connected.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This API executes the callback normally only on PC/2-in-1 devices and does not execute the callback on other devices.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information about the target AppServiceExtensionAbility instance, including the ability name and bundle name. |

**Example**

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[AppServiceExtAbility]';

export default class AppServiceExtAbility extends AppServiceExtensionAbility {
  onCreate(want: Want) {
    hilog.info(0x0000, TAG, `onCreate, want: ${want.abilityName}`);
  }
}
```

#### onDestroy

onDestroy(): void

When an AppServiceExtensionAbility instance is destroyed, the system triggers this callback. Applications can perform operations such as resource cleanup in this API, for example, unregistering listeners.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This API executes the callback normally only on PC/2-in-1 devices and does not execute the callback on other devices.

**Example**

```
import { AppServiceExtensionAbility } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[AppServiceExtAbility]';

export default class AppServiceExtAbility extends AppServiceExtensionAbility {
  onDestroy() {
    hilog.info(0x0000, TAG, `onDestroy`);
  }
}
```

#### onRequest

onRequest(want: Want, startId: number): void

Called each time an AppServiceExtensionAbility instance is started by calling [startAppServiceExtensionAbility()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startappserviceextensionability20).

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This API executes the callback normally only on PC/2-in-1 devices and does not execute the callback on other devices.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information about the target AppServiceExtensionAbility instance, including the ability name and bundle name. |
| startId | number | Yes | Number of times the instance has been started. The initial value is **1** for the first start, and it increments automatically for subsequent starts. |

**Example**

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[AppServiceExtAbility]';

export default class AppServiceExtAbility extends AppServiceExtensionAbility {
  onRequest(want: Want, startId: number) {
    hilog.info(0x0000, TAG, `onRequest, want: ${want.abilityName}, startId: ${startId}`);
  }
}
```

#### onConnect

onConnect(want: Want): rpc.RemoteObject

Called when an AppServiceExtensionAbility instance is connected by calling [connectAppServiceExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#connectappserviceextensionability20).

Applications need to return a RemoteObject in this callback for communication between the client and the server. When an AppServiceExtensionAbility instance is in a connected state, if the caller initiates a new connection, the system returns the cached RemoteObject instead of calling **onConnect()** again.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This API executes the callback normally only on PC/2-in-1 devices and does not execute the callback on other devices.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want type information passed when the caller connects to the current AppServiceExtensionAbility instance, including the Ability name, Bundle name, and so on. |

**Return value**

| Type | Description |
| --- | --- |
| [rpc.RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#iremoteobject) | A RemoteObject used for communication between the server and client. |

**Example**

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { rpc } from '@kit.IPCKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[AppServiceExtAbility]';

class StubTest extends rpc.RemoteObject {
  constructor(des: string) {
    super(des);
  }

  onConnect(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence, option: rpc.MessageOption) {
  }
}

export default class AppServiceExtAbility extends AppServiceExtensionAbility {
  onConnect(want: Want) {
    hilog.info(0x0000, TAG, `onConnect, want: ${want.abilityName}`);
    return new StubTest('test');
  }
}
```

#### onDisconnect

onDisconnect(want: Want): void

Called when all connections to an AppServiceExtensionAbility instance are interrupted.

**System capability**: SystemCapability.Ability.AbilityRuntime.Core

**Device Behavior Differences**: This API executes the callback normally only on PC/2-in-1 devices and does not execute the callback on other devices.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information passed by the caller when the AppServiceExtensionAbility instance was most recently started or connected. This includes information such as the ability name and bundle name. |

**Example**

```
import { AppServiceExtensionAbility, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[AppServiceExtAbility]';

export default class AppServiceExtAbility extends AppServiceExtensionAbility {
  onDisconnect(want: Want) {
    hilog.info(0x0000, TAG, `onDisconnect, want: ${want.abilityName}`);
  }
}
```
