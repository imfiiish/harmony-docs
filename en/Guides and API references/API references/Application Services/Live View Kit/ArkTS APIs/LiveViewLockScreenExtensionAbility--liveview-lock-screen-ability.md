---
title: "LiveViewLockScreenExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-ability
fileName: liveview-lock-screen-ability
lang: en
section: "Guides and API references > API references > Application Services > Live View Kit > ArkTS APIs"
updated: "2026-12-02 11:54:56"
---
# LiveViewLockScreenExtensionAbility

**LiveViewLockScreenExtensionAbility** is the [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) component for the visual area of the [immersive lock screen live view](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-live-view-0000001955186861#section553375320). It inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability), and is designed for real-time activity scenarios that require displaying rich content on the lock screen. By inheriting from this class and implementing your app's extension components, you can visually present more data and provide more quick actions directly on the lock screen without requiring the user to unlock the device.

**Since:** 5.0.0(12)

#### Constraints

- **LiveViewLockScreenExtensionAbility** runs in an independent subprocess and cannot start other abilities across processes.
- To ensure system security and stability and prevent **LiveViewLockScreenExtensionAbility** from abusing system resources, the system restricts its capabilities. Referencing certain modules is not supported. For details, please refer to the [Appendix](#appendix).

#### Modules to Import

```
import { LiveViewLockScreenExtensionAbility } from '@kit.LiveViewKit';
```

**Device behavior differences:** This module is supported on phones and tablets, but does not work on other devices.

#### LiveViewLockScreenExtensionAbility

Lock screen immersive live view extension ability, which inherits from [UIExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-uiextensionability).

**Model restriction:** The attributes can be used only in the stage model.

**System capability:** SystemCapability.LiveView.LiveViewService

**Device behavior differences:** This API is supported on phones and tablets, but does not work on other devices.

**Since:** 5.0.0(12)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [LiveViewLockScreenExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-lock-screen-context) | No | No | Context of **LiveViewLockScreenExtensionAbility**, which inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### Example

```
import { LiveViewLockScreenExtensionAbility } from '@kit.LiveViewKit';
import { UIExtensionContentSession, Want } from '@kit.AbilityKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class LiveViewLockScreenExtAbility extends LiveViewLockScreenExtensionAbility {
  onCreate(): void {
    hilog.info(0x0000, 'LiveViewLockScreenTag', 'LiveViewLockScreenExtAbility onCreate begin.');
  }

  onSessionCreate(want: Want, session: UIExtensionContentSession): void {
    hilog.info(0x0000, 'LiveViewLockScreenTag', 'LiveViewLockScreenExtAbility onSessionCreate begin.');
    let param: Record<string, UIExtensionContentSession> = {
      'session': session
    };
    let storage: LocalStorage = new LocalStorage(param);

    // Parse parameters passed in liveViewLocalScreenAbilityParameters.
    const parameters = want?.parameters;
    let words: string = parameters?.['words'] ? parameters?.['words'] as string : 'Hello World!';
    storage.setOrCreate('words', words);

    // Load the lock screen immersive live view page.
    session.loadContent('pages/LiveViewLockScreenPage', storage);
  }
}
```

#### Appendix

The following table lists the APIs that **LiveViewLockScreenExtensionAbility** is not allowed to call.

| Kit | Module |
| --- | --- |
| Ability Kit | [@ohos.ability.featureAbility (FeatureAbility Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-featureability) [@ohos.ability.particleAbility (ParticleAbility Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-ability-particleability) [@ohos.bundle.launcherBundleManager (launcherBundleManager Module)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-launcherbundlemanager) [@ohos.continuation.continuationManager (Continuation/Collaboration Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-continuation-continuationmanager) |
| AppGallery Kit | [privacyManager (Privacy Agreement Management Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-privacymanager) |
| ArkData | [@ohos.data.distributedData (Distributed Data Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-data) [@ohos.data.distributedDataObject (Distributed Data Object)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-distributedobject) [@ohos.data.distributedKVStore (Distributed KV Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributedkvstore) |
| ArkUI | [@ohos.window (Window)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window) |
| Audio Kit | [@ohos.multimedia.audio (Audio Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio) |
| AVSession Kit | [@ohos.multimedia.avsession (Media Session Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession) [@ohos.multimedia.avCastPicker (AVCastPicker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-avcastpicker) |
| Background Tasks Kit | [@ohos.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundtaskmanager) [@ohos.resourceschedule.backgroundTaskManager (Background Task Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-resourceschedule-backgroundtaskmanager) [@ohos.reminderAgent (Agent-powered Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagent) [@ohos.reminderAgentManager (Agent-powered Reminder)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager) |
| Basic Services Kit | [@ohos.account.appAccount (Application Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-appaccount) [@ohos.account.distributedAccount (Distributed Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-account) [@ohos.account.osAccount (OS Account Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-osaccount) [@ohos.request (Upload and Download)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-request) [@ohos.wallpaper (Wallpaper)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-wallpaper) [@ohos.pasteboard (Pasteboard)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard) |
| Calendar Kit | [@ohos.calendarManager (Calendar Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-calendarmanager) |
| Camera Kit | [@ohos.multimedia.camera (Camera Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera) [@ohos.multimedia.cameraPicker (Camera Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker) |
| Connectivity Kit | [@ohos.connectedTag (Active Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-connectedtag) [@ohos.nfc.cardEmulation (Standard NFC Card Emulation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cardemulation) [@ohos.nfc.controller (Standard NFC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfccontroller) [@ohos.nfc.tag (Standard NFC Tags)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctag) [nfctech (Standard NFC Technologies)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-nfctech) [tagSession (Standard NFC Tag Session)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-tagsession) |
| Contacts Kit | [@ohos.contact (Contacts)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact) |
| Core File Kit | [@ohos.file.picker (Picker)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker) |
| Form Kit | [@ohos.app.form.formInfo (formInfo)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#forminfo) [@ohos.application.formError (formError)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-formerror) |
| Map Kit | [sceneMap (Scenario-specific Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-scenemap) |
| MDM Kit | [@ohos.enterprise.adminManager (Administrator Permission Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-adminmanager) [@ohos.enterprise.deviceInfo (Device Information Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-deviceinfo) |
| Media Kit | [@ohos.multimedia.media (Media Kit)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media) |
| Media Library Kit | [@ohos.file.sendablePhotoAccessHelper (Album Management Based on a Sendable Object)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sendablephotoaccesshelper) [@ohos.file.AlbumPickerComponent (AlbumPickerComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-albumpickercomponent) [@ohos.file.PhotoPickerComponent (PhotoPickerComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent) [@ohos.file.RecentPhotoComponent (RecentPhotoComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent) [@ohos.multimedia.movingphotoview (MovingPhotoView)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-multimedia-movingphotoview) [@ohos.file.photoAccessHelper (Album Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-photoaccesshelper) |
| Notification Kit | [@ohos.notification (Notification)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notification) [@ohos.notificationManager (NotificationManager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager) |
| Payment Kit | [paymentService (HarmonyOS Payment Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice) |
| Performance Analysis Kit | [@ohos.hidebug (HiDebug)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug) |
| Scan Kit | [customScan (Barcode Scanning by Custom UI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api) [detectBarcode (Recognizing Barcodes in an Image)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-imagedecode) [generateBarcode (Barcode Image Generation)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-generatebarcode) [scanBarcode (Scanning Barcodes Using the Default UI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scanbarcode-api) [scanCore (Common Barcode Scanning Information)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-scancore) |
| Sensor Service Kit | [@ohos.vibrator (Vibrator)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-vibrator) |
| Service Collaboration Kit | [devicePicker (Device Selection Controller)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-devicepicker) [CollaborationDevicePicker (Hopping Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationdevicepicker) |
| Share Kit | [systemShare (System Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share) [harmonyShare (Huawei Share)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share) |
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) [@ohos.telephony.data (Cellular Data)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-telephony-data) [@ohos.telephony.observer (observer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) [@ohos.telephony.radio (Network Search)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-radio) [@ohos.telephony.sim (SIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| User Authentication Kit | [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth) |
| Vision Kit | [CardRecognition (Card Recognition Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-card-recognition) [DocumentScanner (Document Scanning Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-document-scanner) |
