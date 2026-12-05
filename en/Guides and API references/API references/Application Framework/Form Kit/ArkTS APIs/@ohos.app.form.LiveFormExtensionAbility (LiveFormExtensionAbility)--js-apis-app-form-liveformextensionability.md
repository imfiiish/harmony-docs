---
title: "@ohos.app.form.LiveFormExtensionAbility (LiveFormExtensionAbility)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-liveformextensionability
fileName: js-apis-app-form-liveformextensionability
lang: en
section: "Guides and API references > API references > Application Framework > Form Kit > ArkTS APIs"
updated: "2026-12-02 11:55:46"
---
# @ohos.app.form.LiveFormExtensionAbility (LiveFormExtensionAbility)

The **LiveFormExtensionAbility** module, which inherits from [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-extensionability), provides interactive widget functions, including receiving notifications for creating and destroying interactive widgets.

The initial APIs of this module are supported since API version 20. Newly added APIs will be marked with a superscript to indicate their earliest API version.

The APIs of this module can be used only in the stage model.

#### Constraints

To ensure system security and stability and prevent LiveFormExtensionAbility from abusing system resources, the system manages and controls its capabilities and does not support the reference to some modules. For details, see [Appendix](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-liveformextensionability#appendix).

#### Modules to Import

```
import { LiveFormExtensionAbility } from '@kit.FormKit';
```

#### LiveFormExtensionAbility

Interactive widget extension class, which implements the provider functions of interactive widgets, including APIs for the interactive widget provider to receive notifications of interactive widget creation and destruction. You can implement widget initialization, data binding, resource cleanup, and other logic in the callbacks. [onLiveFormCreate](#onliveformcreate) is triggered when the user switches the interactive widget to the active state, and is used for initialization and data binding. [onLiveFormDestroy](#onliveformdestroy) is triggered when the user switches the interactive widget to the inactive state, and is used for resource cleanup. The two callbacks together form a complete lifecycle management mechanism. Ensure that resources allocated in **onLiveFormCreate** are properly released in **onLiveFormDestroy**.

#### Properties

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Atomic service API**: This API can be used in atomic services since API version 20.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [LiveFormExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-liveformextensioncontext) | No | No | Context of the **LiveFormExtensionAbility**. This context is inherited from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onLiveFormCreate

onLiveFormCreate(liveFormInfo: LiveFormInfo, session: UIExtensionContentSession): void

Callback invoked when a **LiveFormExtensionAbility** instance is created. When the user switches to the active state of the interactive widget, the system automatically calls this callback. You can perform widget initialization, data binding, and other operations in this callback.

**Pairing requirements**

- This function and onLiveFormDestroy() must be used in pairs to form a complete interactive widget lifecycle.
- When the interactive widget switches to the inactive state, the system automatically calls onLiveFormDestroy() for resource cleanup.
- Ensure that resources requested in onLiveFormCreate are properly released in onLiveFormDestroy to avoid memory leaks.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Atomic service API**: This API can be used in atomic services since API version 20.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| liveFormInfo | [LiveFormInfo](#liveforminfo) | Yes | Information about the interactive widget, which identifies an interactive widget in the active state, including the widget ID and other information. |
| session | [UIExtensionContentSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensioncontentsession) | Yes | UI session object of the LiveFormExtensionAbility, which manages the interaction session with the widget. |

**Example**

```
import { UIExtensionContentSession } from '@kit.AbilityKit';
import { LiveFormExtensionAbility, LiveFormInfo } from '@kit.FormKit';

const TAG: string = '[testTag] LiveFormExtAbility';

export default class LiveFormExtAbility extends LiveFormExtensionAbility {
  onLiveFormCreate(liveFormInfo: LiveFormInfo, session: UIExtensionContentSession) {
    console.info(TAG, `onLiveFormCreate, formId: ${liveFormInfo.formId}`);
  }
}
```

#### onLiveFormDestroy

onLiveFormDestroy(liveFormInfo: LiveFormInfo): void

Called to clear resources when this **LiveFormExtensionAbility** is destroyed.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Atomic service API**: This API can be used in atomic services since API version 20.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| liveFormInfo | [LiveFormInfo](#liveforminfo) | Yes | Interactive widget information, used to identify an interactive widget in the inactive state, including the widget ID and other information. |

**Example**

```
import { LiveFormExtensionAbility, LiveFormInfo } from '@kit.FormKit';

const TAG: string = '[testTag] LiveFormExtAbility';

export default class LiveFormExtAbility extends LiveFormExtensionAbility {
  onLiveFormDestroy(liveFormInfo: LiveFormInfo) {
    console.info(TAG, `onLiveFormDestroy, liveFormInfo: ${liveFormInfo.formId}`);
  }
}
```

#### LiveFormInfo

Defines the interactive widget information.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.Ability.Form

**Atomic service API**: This API can be used in atomic services since API version 20.

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| formId | string | No | No | Widget ID. |
| rect | [formInfo.Rect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#rect20) | No | No | Widget location and dimensions. |
| borderRadius | number | No | No | Corner radius of the widget. The value is greater than or equal to 0, in vp. |

#### Appendix

LiveFormExtensionAbility does not support the reference to the following modules.

| Kit Name | Module Name |
| --- | --- |
| AbilityKit | [Context (Context Base Class of the Stage Model)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context) [UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext) [@ohos.ability.featureAbility (FeatureAbility module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability) [@ohos.ability.particleAbility (ParticleAbility module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-particleability) [@ohos.bundle.launcherBundleManager (launcherBundleManager module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-launcherbundlemanager) [@ohos.continuation.continuationManager (migration/collaboration management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager) |
| BasicServicesKit | [@ohos.account.appAccount (App Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-appaccount) [@ohos.account.distributedAccount (Distributed Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-account) [@ohos.account.osAccount (System Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount) [@ohos.pasteboard (Pasteboard)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard) [@ohos.request (Upload and Download)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-request) [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) |
| BackgroundTasksKit | [@ohos.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundtaskmanager) [@ohos.resourceschedule.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager) [@ohos.reminderAgent (Background Agent Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagent) [@ohos.reminderAgentManager (Background Agent Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| CalendarKit | [@ohos.calendarManager (Calendar Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-calendarmanager) |
| ConnectivityKit | [@ohos.connectedTag (Active Tag)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag) [@ohos.nfc.cardEmulation (Standard NFC - Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation) [@ohos.nfc.controller (Standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller) [@ohos.nfc.tag (Standard NFC - Tag)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag) [nfctech (Standard NFC - Tag Nfc Technology)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech) [tagSession (Standard NFC - Tag TagSession)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-tagsession) |
| ContactsKit | [@ohos.contact (Contacts)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact) |
| ArkData | [@ohos.data.distributedData (Distributed Data Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-data) [@ohos.data.distributedDataObject (Distributed Data Object)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-distributedobject) [@ohos.data.distributedKVStore (Distributed KV Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedkvstore) |
| MDMKit | [@ohos.enterprise.adminManager (Admin Permission Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager) [@ohos.enterprise.deviceInfo (Device Information Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-deviceinfo) |
| CoreFileKit | [@ohos.file.picker (Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) |
| MediaLibraryKit | [@ohos.file.sendablePhotoAccessHelper (Sendable-Based Album Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendablephotoaccesshelper) [@ohos.file.AlbumPickerComponent (Album Picker Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-albumpickercomponent) [@ohos.file.PhotoPickerComponent (PhotoPicker Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent) [@ohos.file.RecentPhotoComponent (Recent Photo Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent) [@ohos.multimedia.movingphotoview (Moving Photo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview) |
| PerformanceAnalysisKit | [@ohos.hidebug (Debug)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) |
| AudioKit | [@ohos.multimedia.audio (Audio Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio) |
| CameraKit | [@ohos.multimedia.cameraPicker (Camera Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker) [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera) |
| AVSessionKit | [@ohos.multimedia.avCastPicker (Cast Picker Component)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker) [@ohos.multimedia.avsession (Media Session Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession) |
| MediaKit | [@ohos.multimedia.media (Media Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media) |
| NotificationKit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| TelephonyKit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) [@ohos.telephony.data (Cellular Data)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-telephony-data) [@ohos.telephony.observer (Observer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) [@ohos.telephony.radio (Network Search)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-radio) [@ohos.telephony.sim (SIM Card Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| UserAuthenticationKit | [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth) |
| ArkUI | [@ohos.window (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) |
| MapKit | [sceneMap (Scenario-based Controls)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap) |
| ServiceCollaborationKit | [devicePicker (Device Selection Controller)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker) [CollaborationDevicePicker (Hopping Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) |
| ShareKit | [systemShare (System Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share) [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share) |
| VisionKit | [CardRecognition (Card Recognition Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-card-recognition#section143611912403) [DocumentScanner (Document Scanning Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-document-scanner#section143611912403) |
| ScanKit | [Scan Kit](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-api) |
