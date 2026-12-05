---
title: "@ohos.selectionInput.SelectionExtensionAbility (SelectionExtensionAbility)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionextensionability
fileName: js-apis-selectioninput-selectionextensionability
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > Data File Processing"
updated: "2026-12-02 12:02:39"
---
# @ohos.selectionInput.SelectionExtensionAbility (SelectionExtensionAbility)

This module provides APIs for word selection extension, which can implement extended interactions such as searching and translating text using a mouse or touchpad. Word selection extension services can be customized by inheriting SelectionExtensionAbility. You need to declare this ExtensionAbility in the project configuration. For details, see [Developing a Word Selection Extension Ability](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/selection-services-application-guide). This module provides the following capabilities:

- Lifecycle management: Use the onConnect and onDisconnect callbacks to process the connection and disconnection logic.
- context: You can use context to call startAbility to start the target ability in the same app, or use context as an input parameter of createPanel to create a word selection panel.

- The initial APIs of this module are supported since API version 24. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- This module is supported only on PCs/2-in-1 devices. You can use canIUse('SystemCapability.SelectionInput.Selection') to check whether the current device supports the capability.

#### Modules to Import

```
import { SelectionExtensionAbility } from '@kit.BasicServicesKit';
```

#### SelectionExtensionAbility

**System capability**: SystemCapability.SelectionInput.Selection

**Model restriction**: This API can be used only in the stage model.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [SelectionExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionextensioncontext) | No | No | Context of the **SelectionExtensionAbility**. This context is inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). You can use **context** to call [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionextensioncontext#startability) to start the target ability in the same app, or use **context** as an input parameter of [createPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionmanager#createpanel) to create a word selection panel. |

#### onConnect

onConnect(want: Want): rpc.RemoteObject

Defines a callback triggered when the client connects to the **SelectionExtensionAbility**. You can return an RPC object in this callback to establish an IPC connection between the client and the server. You need to return a communication stub object that inherits **rpc.RemoteObject**. The system passes the stub object to the client, which then uses the stub object to communicate with the **SelectionExtensionAbility** through IPC.

**System capability**: SystemCapability.SelectionInput.Selection

**Model restriction**: This API can be used only in the stage model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want#want) | Yes | **Want** object passed by the system when the **SelectionExtensionAbility** is connected. The object contains the description information such as the ability name and bundle name. It is used to obtain the ability connection configuration in the **onConnect** callback so that the corresponding initialization logic can be executed. |

**Return value**

| Type | Description |
| --- | --- |
| [rpc.RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#iremoteobject) | **RemoteObject** communication stub object. You need to implement the remote message processing method (for example, **onRemoteMessageRequest**) of this object. The system passes this object to the client for IPC. |

**Example**

```
import { SelectionExtensionAbility } from '@kit.BasicServicesKit';
import { rpc } from '@kit.IPCKit';
import { Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[SelectionExtensionAbility]';

// Define the RPC stub class for IPC between the client and server.
class StubTest extends rpc.RemoteObject {
  constructor(descriptor: string) {
    super(descriptor);
  }
  onRemoteMessageRequest(
    code: number,
    data: rpc.MessageSequence,
    reply: rpc.MessageSequence,
    options: rpc.MessageOption
  ): boolean | Promise<boolean> {
    return true;
  }
}

class ServiceExtAbility extends SelectionExtensionAbility {
  // Implement the onConnect lifecycle callback to return the RPC object when the client connects to the SelectionExtensionAbility.
  onConnect(want: Want): rpc.RemoteObject {
    hilog.info(0x0000, TAG, `onConnect, want: ${want.abilityName}`);
    // Return the RPC stub object for establishing IPC between the client and server.
    return new StubTest('test');
  }
}
```

#### onDisconnect

onDisconnect(): void

Defines a callback triggered when the client disconnects from the **SelectionExtensionAbility** (for example, when the user disables the word selection function or switches the word selection app). You can perform cleanup operations for the **onConnect** callback in this callback. For example, you can call [destroyPanel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionmanager#destroypanel) to destroy the created panel, or call [off('selectionCompleted')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-selectioninput-selectionmanager#selectionmanageroffselectioncompleted) to unsubscribe from the word selection completion event.

The callback is triggered only when the **SelectionExtensionAbility** is disconnected normally. It is not triggered in cases of abnormal disconnection (for example, process termination due to low memory conditions).

**System capability**: SystemCapability.SelectionInput.Selection

**Model restriction**: This API can be used only in the stage model.

**Example**

```
import { SelectionExtensionAbility } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

const TAG: string = '[SelectionExtensionAbility]';

class ServiceExtAbility extends SelectionExtensionAbility {
  // Implement the onDisconnect lifecycle callback to perform cleanup operations when the client disconnects from the SelectionExtensionAbility.
  onDisconnect(): void {
    hilog.info(0x0000, TAG, `onDisconnect`);
  }
}
```
