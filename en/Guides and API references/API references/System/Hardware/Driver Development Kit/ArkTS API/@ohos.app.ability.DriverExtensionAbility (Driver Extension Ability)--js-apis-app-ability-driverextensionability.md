---
title: "@ohos.app.ability.DriverExtensionAbility (Driver Extension Ability)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-driverextensionability
fileName: js-apis-app-ability-driverextensionability
lang: en
section: "Guides and API references > API references > System > Hardware > Driver Development Kit > ArkTS API"
updated: "2026-12-02 12:00:57"
---
# @ohos.app.ability.DriverExtensionAbility (Driver Extension Ability)

The **DriverExtensionAbility** module provides the ExtensionAbility related to drivers. It provides lifecycle callbacks to be invoked when a driver is created, destroyed, connected, or disconnected.

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Constraints

To ensure system security and stability and prevent **DriverExtensionAbility** from abusing system resources, the system restricts its capabilities. Referencing certain modules is not supported. For details, see [Appendix](#appendix).

#### Modules to Import

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
```

#### DriverExtensionAbility

#### Properties

The DriverExtensionAbility class, which contains the context environment definition of the driver extension.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | DriverExtensionContext | No | No | Context of the DriverExtension. This context inherits from ExtensionContext. |

#### onInit

onInit(want: Want): void

Called when a DriverExtensionAbility is created to initialize the service logic.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information related to this DriverExtensionAbility, including the ability name and bundle name. |

**Example**

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
import { Want } from '@kit.AbilityKit';

class DriverExt extends DriverExtensionAbility {
  onInit(want: Want) {
    console.info(`onInit, want: ${want.abilityName}`);
  }
}
```

#### onRelease

onRelease(): void

Called when this DriverExtensionAbility is destroyed to clear resources.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Example**

```
class DriverExt extends DriverExtensionAbility {
  onRelease() {
    console.info('onRelease');
  }
}
```

#### onConnect

onConnect(want: Want): rpc.RemoteObject | Promise<rpc.RemoteObject>

Called following [onCreate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#oncreate). A [RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject) object is returned for communication between the server and client.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information related to this DriverExtensionAbility, including the ability name and bundle name. |

**Return value**

| Type | Description |
| --- | --- |
| rpc.[RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject) \| Promise<rpc.[RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject)> | A **RemoteObject** object is returned for communication between the server and client, or a **Promise** object returns the **RemoteObject** object used for communication. |

**Example**

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
import { rpc } from '@kit.IPCKit';
import { Want } from '@kit.AbilityKit';

class StubTest extends rpc.RemoteObject {
    constructor(des: string) {
        super(des);
    }
    onRemoteMessageRequest(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence, option: rpc.MessageOption) {
      // This interface must be overridden.
      return true;
    }
}
class DriverExt extends DriverExtensionAbility {
  onConnect(want: Want) {
    console.info(`onConnect , want: ${want.abilityName}`);
    return new StubTest('test');
  }
}
```

If the returned [RemoteObject](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc#remoteobject) object depends on an asynchronous API, you can use the asynchronous lifecycle.

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
import { rpc } from '@kit.IPCKit';
import { Want } from '@kit.AbilityKit';

class StubTest extends rpc.RemoteObject {
    constructor(des: string) {
        super(des);
    }
    onRemoteMessageRequest(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence, option: rpc.MessageOption) {
      // This interface must be overridden.
      return true;
    }
}
async function getDescriptor() {
    // Call the asynchronous function.
    return 'asyncTest';
}
class DriverExt extends DriverExtensionAbility {
  async onConnect(want: Want) {
    console.info(`onConnect , want: ${want.abilityName}`);
    let descriptor = await getDescriptor();
    return new StubTest(descriptor);
  }
}
```

#### onDisconnect

onDisconnect(want: Want): void | Promise<void>

Called when a client is disconnected from this **DriverExtensionAbility**.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information related to this DriverExtensionAbility, including the ability name and bundle name. |

**Return value**

| Type | Description |
| --- | --- |
| void \| Promise<void> | Empty value, or promise used to return the value. |

**Example**

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
import { Want } from '@kit.AbilityKit';

class DriverExt extends DriverExtensionAbility {
  onDisconnect(want: Want) {
    console.info(`onDisconnect, want: ${want.abilityName}`);
  }
}
```

After the **onDisconnect** lifecycle callback is executed, the application may exit. As a result, the asynchronous function in **onDisconnect** may fail to be executed correctly, for example, asynchronously writing data to the database. The asynchronous lifecycle can be used to ensure that the subsequent lifecycle continues after the asynchronous **onDisconnect** is complete.

```
import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
import { Want } from '@kit.AbilityKit';

class DriverExt extends DriverExtensionAbility {
  async onDisconnect(want: Want) {
    console.info(`onDisconnect, want: ${want.abilityName}`);
    // Call the asynchronous function.
  }
}
```

#### onDump

onDump(params: Array<string>): Array<string>

Dumps client information. You are advised not to dump sensitive information.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Driver.ExternalDevice

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | Array<string> | Yes | List of parameters of the dump command. |

**Return value**

| Type | Description |
| --- | --- |
| Array<string> | An array of strings containing the dumped client information. |

**Example**

```
class DriverExt extends DriverExtensionAbility {
    onDump(params: Array<string>) {
        console.info(`dump, params: ${JSON.stringify(params)}`);
        return ['params'];
    }
}
```

#### DriverExtensionContext

type DriverExtensionContext = _DriverExtensionContext;

**DriverExtensionAbility** context.

**System capability**: SystemCapability.Driver.ExternalDevice

| Type | Description |
| --- | --- |
| _DriverExtensionContext | **DriverExtensionAbility** context, which is inherited from **ExtensionContext**. For details about how to use the context, see [DriverExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-driverextensioncontext). |

#### Appendix

The following modules cannot be referenced in the **DriverExtensionAbility**.

| Kit | Module |
| --- | --- |
| Ability Kit | [@ohos.abilityAccessCtrl (Application Access Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl) |
| Ability Kit | [@ohos.ability.particleAbility (ParticleAbility Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-particleability) |
| Ability Kit | [@ohos.app.ability.abilityManager (Ability Information Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitymanager) |
| Ability Kit | [@ohos.app.ability.appManager (Application Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmanager) |
| Ability Kit | [@ohos.application.appManager (appManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-appmanager) |
| Ability Kit | [@ohos.bundle (Bundle Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundle) |
| Ability Kit | [@ohos.bundle.bundleManager (Bundle Management Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager) |
| Ability Kit | [@ohos.bundle.defaultAppManager (Default Application Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-defaultappmanager) |
| Ability Kit | [@ohos.bundle.launcherBundleManager (launcherBundleManager Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-launcherbundlemanager) |
| Ability Kit | [Context (Context Base Class of the Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) |
| Ability Kit | [@ohos.continuation.continuationManager (Continuation/Collaboration Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager) |
| ArkData | [@ohos.data.distributedData (Distributed Data Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-data) |
| ArkData | [@ohos.data.distributedDataObject (Distributed Data Object)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-distributedobject) |
| ArkData | [@ohos.data.distributedKVStore (Distributed KV Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedkvstore) |
| ArkData | [@ohos.data.rdb (RDB Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-rdb) |
| ArkUI | [@ohos.screenshot (Screenshot)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-screenshot) |
| Background Tasks Kit | [@ohos.reminderAgent (Agent-powered Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagent) |
| Background Tasks Kit | [@ohos.reminderAgentManager (Agent-powered Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| Background Tasks Kit | [@ohos.resourceschedule.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager) |
| Background Tasks Kit | [@ohos.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundtaskmanager) |
| Background Tasks Kit | [@ohos.bundleState (Device Usage Statistics)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-deviceusagestatistics) |
| Basic Services Kit | [@ohos.account.appAccount (Application Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-appaccount) |
| Basic Services Kit | [@ohos.account.distributedAccount (Distributed Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-account) |
| Basic Services Kit | [@ohos.account.osAccount (OS Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount) |
| Basic Services Kit | [@ohos.deviceInfo (Device Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info) |
| Basic Services Kit | [@ohos.power (Power Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-power) |
| Basic Services Kit | [@ohos.request (Upload and Download)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-request) |
| Basic Services Kit | [@ohos.runningLock (RunningLock)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-runninglock) |
| Basic Services Kit | [@ohos.settings (Data Item Settings)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings) |
| Basic Services Kit | [@ohos.systemTime (System Time and Time Zone)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-time) |
| Basic Services Kit | [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) |
| Connectivity Kit | [@ohos.bluetooth (Bluetooth)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetooth) |
| Connectivity Kit | [@ohos.bluetoothManager (Bluetooth)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bluetoothmanager) |
| Connectivity Kit | [@ohos.connectedTag (Active Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag) |
| Connectivity Kit | [@ohos.nfc.cardEmulation (Standard NFC Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation) |
| Connectivity Kit | [@ohos.nfc.controller (Standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller) |
| Connectivity Kit | [@ohos.nfc.tag (Standard NFC Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag) |
| Connectivity Kit | [@ohos.wifi (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifi) |
| Connectivity Kit | [@ohos.wifiext (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifiext) |
| Connectivity Kit | [@ohos.wifiManager (WLAN)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanager) |
| Connectivity Kit | [@ohos.wifiManagerExt (WLAN Extension)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wifimanagerext) |
| Contacts Kit | [@ohos.contact (Contacts)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact) |
| Core File Kit | [@ohos.file.storageStatistics (Application Storage Statistics)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-storage-statistics) |
| Form Kit | [@ohos.application.formError (formError)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formerror) |
| IME Kit | [@ohos.inputMethod (Input Method Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod) |
| Location Kit (Geolocation) | [@ohos.geolocation (Geolocation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocation) |
| Location Kit (Geolocation) | [@ohos.geoLocationManager (Geolocation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager) |
| MDM Kit (Enterprise Device Management Service) | [@ohos.enterprise.adminManager (Administrator Permission Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager) |
| MDM Kit (Enterprise Device Management Service) | [@ohos.enterprise.deviceInfo (Device Information Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-deviceinfo) |
| Media Library Kit (Media File Management Service) | @ohos.multimedia.mediaLibrary [Module Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper) |
| Network Kit | [@ohos.net.connection (Network Connection Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-connection) |
| Network Kit | [@ohos.net.ethernet (Ethernet Connection Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-ethernet) |
| Network Kit | [@ohos.net.http (Data Request)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-http) |
| Network Kit | [@ohos.net.sharing (Network Sharing)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-net-sharing) |
| Network Kit | [@ohos.net.socket (Socket Connection)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-socket) |
| Network Kit | [@ohos.net.webSocket (WebSocket Connection)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-websocket) |
| Notification Kit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) |
| Notification Kit | [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| Performance Analysis Kit | [@ohos.hidebug (HiDebug)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) |
| Sensor Service Kit | [@ohos.sensor (Sensor)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sensor) |
| Sensor Service Kit | [@ohos.vibrator (Vibrator)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator) |
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) |
| Telephony Kit | [@ohos.telephony.data (Cellular Data)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-telephony-data) |
| Telephony Kit | [@ohos.telephony.observer (Telephony Service Status Listening)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) |
| Telephony Kit | [@ohos.telephony.radio (Network Search)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-radio) |
| Telephony Kit | [@ohos.telephony.sim (SIM Card Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) |
| Telephony Kit | [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
