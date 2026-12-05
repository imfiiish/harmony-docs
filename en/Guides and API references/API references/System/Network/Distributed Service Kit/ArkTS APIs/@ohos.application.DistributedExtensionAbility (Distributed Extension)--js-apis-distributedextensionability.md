---
title: "@ohos.application.DistributedExtensionAbility (Distributed Extension)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedextensionability
fileName: js-apis-distributedextensionability
lang: en
section: "Guides and API references > API references > System > Network > Distributed Service Kit > ArkTS APIs"
updated: "2026-12-02 12:01:30"
---
# @ohos.application.DistributedExtensionAbility (Distributed Extension)

The **DistributedExtensionAbility** module provides the base class for extension capabilities in multi-device collaboration scenarios (for example, dedicated communication services between wearables and mobile phones).

As the base class for extending capabilities in multi-device collaboration scenarios, this module provides the following capabilities:

- **Lifecycle management**: provides lifecycle callbacks **onCreate**, **onCollaborate**, and **onDestroy**, covering the complete lifecycle of a collaborative ExtensionAbility from creation to destruction. This allows your app to execute service logic such as initialization, collaborative decision-making, and resource cleanup at different stages.
- **Collaborative decision-making**: provides the **onCollaborate** callback to help an app determine whether to accept (**ACCEPT**/**REJECT**) a collaboration request based on the collaboration parameters transmitted by the caller during cross-device startup. This allows the app to flexibly control whether to continue the collaboration process.
- **Context**: provides the **distributedExtensionContext**, which allows you to connect to and disconnect from a remote **ServiceExtensionAbility** to implement cross-device service calling and data exchange.

The following figure shows the core class structure of the collaboration extension and its relationship with the context and custom subclass.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/ArlXdW23QKObvX3oP8Pg7w/en-us_image_0000002800271938.png?HW-CC-KV=V1&HW-CC-Date=20261205T130558Z&HW-CC-Expire=31536000000&HW-CC-Sign=89E146D9A7698E5533E43CE42A6957F71F19B8C21B19BCF5EBB4E74B6E25F5D5)

As shown in the preceding figure:

- Inheritance relationship:** DistributedExtensionContext** inherits from ExtensionContext, and the custom subclass is inherited from DistributedExtensionAbility.
- Composition relationship: DistributedExtensionAbility has the context attribute of the DistributedExtensionContext type and provides collaboration capabilities such as connecting to and disconnecting from the remote ServiceExtensionAbility.

You can obtain the capabilities for multi-device collaboration by inheriting **DistributedExtensionAbility** and implementing the **onCreate**, **onCollaborate**, and **onDestroy** lifecycle callbacks.

The initial APIs of this module are supported since API version 20. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Modules to Import

```
import { DistributedExtensionAbility } from '@kit.DistributedServiceKit';
```

#### DistributedExtensionAbility

#### Attributes

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.DistributedSched.AppCollaboration

**Device behavior differences**: If this API is called on a wearable device that does not support distributed services, it does not work.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | DistributedExtensionContext | No | No | Context of the **DistributedExtension**. This context inherits from **ExtensionContext**. |

#### onCreate

onCreate(want: Want): void

Callback invoked to initialize the service logic when a **DistributedExtensionAbility** instance is created.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.DistributedSched.AppCollaboration

**Device behavior differences**: If this API is called on a wearable device that does not support distributed services, it does not work.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| want | [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want) | Yes | Want information related to the current extension, which is used to carry the initialization configuration required for creating the extension. |

**Example**

```
import { Want } from '@kit.AbilityKit';
import { DistributedExtensionAbility } from '@kit.DistributedServiceKit';

export default class DistributedExtension extends DistributedExtensionAbility {
  onCreate(want: Want) {
    console.info(`DistributedExtension Create ok`);
    console.info(`DistributedExtension on Create want: ${JSON.stringify(want)}`);
    console.info(`DistributedExtension Create end`);
  }
}
```

#### onCollaborate

onCollaborate(wantParam: Record<string, Object>): AbilityConstant.CollaborateResult

Defines an extension lifecycle callback, which is invoked to return the collaboration result in multi-device collaboration scenarios. The returned result determines whether to continue the collaboration process.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.DistributedSched.AppCollaboration

**Device behavior differences**: If this API is called on a wearable device that does not support distributed services, it does not work.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| wantParam | Record<string, Object> | Yes | Collaboration callback parameter, which is a key-value pair object carrying collaboration-related data transmitted by the caller. You can obtain these data through key values such as **ohos.extra.param.key.supportCollaborateIndex** and **CollaborationValues** to determine whether to accept the collaboration request and process the collaboration logic, which affects whether the collaboration process continues. |

**Return value**

| Type | Description |
| --- | --- |
| [AbilityConstant.CollaborateResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilityconstant#collaborateresult18) | Whether the coordinator app accepts the collaboration result. The value **ACCEPT** indicates that the collaboration is accepted and the collaboration process continues. The value **REJECT** indicates that the collaboration is rejected and the collaboration process ends. |

**Example**

```
import { abilityConnectionManager, DistributedExtensionAbility } from '@kit.DistributedServiceKit';
import { AbilityConstant } from '@kit.AbilityKit';

export default class DistributedExtension extends DistributedExtensionAbility {
  onCollaborate(wantParam: Record<string, Object>) {
    console.info(`DistributedExtension onCollabRequest Accept to the result of Ability collaborate`);
    let sessionId = -1;
    const collaborationValues = wantParam["CollaborationValues"] as abilityConnectionManager.CollaborationValues;
    if (!collaborationValues) {
      console.error('Failed to get collaborationValues.');
      return sessionId;
    }
    console.info(`onCollab, collaborationValues: ${JSON.stringify(collaborationValues)}`);
    return AbilityConstant.CollaborateResult.ACCEPT;
  }
}
```

#### onDestroy

onDestroy(): void

Callback invoked to clear resources when a **ServiceExtensionAbility** instance is destroyed.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.DistributedSched.AppCollaboration

**Device behavior differences**: If this API is called on a wearable device that does not support distributed services, it does not work.

**Example**

```
import { DistributedExtensionAbility } from '@kit.DistributedServiceKit';

export default class DistributedExtension extends DistributedExtensionAbility {
  onDestroy() {
    console.info('DistributedExtension onDestroy ok');
  }
}
```

#### Appendix

**DistributedExtensionAbility** does not support referencing the following modules.

| Kit | Module |
| --- | --- |
| Ability Kit | [@ohos.ability.featureAbility (FeatureAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability) |
| Ability Kit | [@ohos.ability.particleAbility (ParticleAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-particleability) |
| Ability Kit | [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) |
| Ability Kit | [@ohos.continuation.continuationManager (Continuation/Collaboration Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager) |
| ArkUI | [@ohos.prompt (Prompt)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-prompt) |
| ArkUI | [@ohos.promptAction (Prompt)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction) |
| ArkUI | [@ohos.screenshot (Screenshot)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-screenshot) |
| Background Tasks Kit | [@ohos.reminderAgent (Agent-powered Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagent) |
| Background Tasks Kit | [@ohos.reminderAgentManager (Agent-Powered Reminders)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| Basic Services Kit | [@ohos.account.appAccount (App Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-appaccount) |
| Basic Services Kit | [@ohos.account.distributedAccount (Distributed Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-account) |
| Basic Services Kit | [@ohos.account.osAccount (System Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount) |
| Basic Services Kit | [@ohos.power (System Power Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-power) |
| Basic Services Kit | [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) |
| Camera Kit | [@ohos.multimedia.cameraPicker (Camera Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker) |
| Connectivity Kit | [@ohos.connectedTag (Active Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag) |
| Connectivity Kit | [nfctech (Standard NFC Technologies)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech) |
| Connectivity Kit | [@ohos.nfc.cardEmulation (Standard NFC Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation) |
| Connectivity Kit | [@ohos.nfc.controller (Standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller) |
| Connectivity Kit | [@ohos.nfc.tag (Standard NFC Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag) |
| Connectivity Kit | [tagSession (Standard NFC Tag Session)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-tagsession) |
| Contacts Kit | [@ohos.contact (Contacts)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact) |
| Core File Kit | [@ohos.file.picker (Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) |
| Form Kit | [@ohos.app.form.formBindingData (formBindingData)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formbindingdata) |
| Form Kit | [@ohos.app.form.FormExtensionAbility (FormExtensionAbility)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability) |
| Form Kit | [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo) |
| Form Kit | [@ohos.app.form.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formprovider) |
| Form Kit | [@ohos.application.formError (formError)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formerror) |
| Form Kit | [@ohos.application.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-forminfo) |
| Form Kit | [@ohos.application.formProvider (formProvider)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formprovider) |
| IME Kit | [@ohos.inputMethod (Input Method Framework)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod) |
| MultimediaKit | @ohos.multimedia.mediaLibrary (Media Library Management) |
| Media Library Kit | [@ohos.file.sendablePhotoAccessHelper (Album Management Based on a Sendable Object)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendablephotoaccesshelper) |
| Media Library Kit | [@ohos.file.AlbumPickerComponent (AlbumPickerComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-albumpickercomponent) |
| Media Library Kit | [@ohos.file.PhotoPickerComponent (PhotoPicker Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent) |
| Media Library Kit | [@ohos.file.RecentPhotoComponent (RecentPhotoComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent) |
| Media Library Kit | [@ohos.multimedia.movingphotoview (MovingPhotoView)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview) |
| Notification Kit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) |
| Notification Kit | [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| Sensor Service Kit | [@ohos.vibrator (Vibrator)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator) |
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) |
| Telephony Kit | [@ohos.telephony.sim (SIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) |
| Telephony Kit | [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| User Authentication Service | [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth) |
| Call Service Kit | [voipCall (In-App Call Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall) |
| Live View Kit | [liveViewManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager) |
| Scan Kit | [customScan (Barcode Scanning by Custom UI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api) |
| Scan Kit | [generateBarcode (Barcode Image Generation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode) |
| Scan Kit | [detectBarcode (Recognizing Barcodes in an Image)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode) |
| Scan Kit | [scanBarcode (Barcode Scanning by Default UI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scanbarcode-api) |
| Scan Kit | [scanCore (Common Barcode Scanning Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scancore) |
