---
title: "LiveViewCardExtensionAbility"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-card-ability
fileName: liveview-card-ability
lang: en
section: "Guides and API references > API references > Application Services > Live View Kit > ArkTS APIs"
updated: "2026-12-02 11:55:03"
---
# LiveViewCardExtensionAbility

**LiveViewCardExtensionAbility** is an [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) component for the custom extension area of live view widgets. It is designed for real-time activity scenarios that require rich custom content in the extension area. By inheriting from this class and implementing the app's extension component, you can present customized content in the live view extension area.

**Since:** 26.0.0

#### Constraints

- **LiveViewCardExtensionAbility** runs in an independent subprocess and cannot start other abilities across processes.
- Network access is not allowed.
- The execution time for this ExtensionAbility is strictly limited to within 80 milliseconds each time. Timeout will cause the custom extension area of the live view to fail to display properly. Therefore, complex or time-consuming processing is prohibited.
- To ensure system security and stability and prevent **LiveViewCardExtensionAbility** from abusing system resources, the system restricts its capabilities. Referencing certain modules is not supported. For details, please refer to the [Appendix](#appendix).

#### Modules to Import

```
import { LiveViewCardExtensionAbility } from '@kit.LiveViewKit';
```

**Device behavior differences:** This module is supported on phones and tablets, but does not take effect on other device types.

#### LiveViewCardExtensionAbility

**Model restriction:** This attribute can be used only in the stage model.

**System capability:** SystemCapability.LiveView.LiveViewService

**Device behavior differences:** This API is supported on phones and tablets, but does not take effect on other device types.

**Since:** 26.0.0

#### Attributes

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| context | [LiveViewCardExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-card-context) | No | No | Context of **LiveViewCardExtensionAbility**, which inherits from [ExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-extensioncontext). |

#### onRender

onRender(param: Record<string, string>): CardInfo

Callback triggered by the system when an instance of the component that you implement by inheriting from the **LiveViewCardExtensionAbility** is loaded. Within **onRender**, you can implement the service logic and UI component rendering for the widget extension area of a live view widget, and return [CardInfo](#cardinfo) to be loaded to the system for page rendering.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.LiveView.LiveViewService

**Device behavior differences:** This API is supported on phones and tablets, but does not take effect on other device types.

**Since:** 26.0.0

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| param | Record<string, string> | Yes | [CustomLayout.abilityParameters](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#customlayout) passed in when you create a custom extension area for a live view widget. By default, it contains the following keys (their values are assigned by the system; manual modifications will not take effect): **ohos.extra.param.key.colorMode**: dark or light mode of the live view widget (**dark**: dark mode; **light**: light mode) **ohos.extra.param.key.fontColor**: font color of the live view widget (the value is in #ARGB format, with a number sign (#) and 8 hexadecimal digits) **ohos.extra.param.key.contentWidth**: width of the live view widget, in vp. (The distance between the left and right borders of the custom extension area and the live view widget borders is 12 vp each; that is, custom extension area width = live view widget width - 12 × 2). |

**Returns:**

| Type | Description |
| --- | --- |
| [CardInfo](#cardinfo) | Widget rendering information object. |

#### CardInfo

Card rendering information object returned by the **onRender** API.

**Model restriction:** This attribute can be used only in the stage model.

**System capability:** SystemCapability.LiveView.LiveViewService

**Device behavior differences:** This API is supported on phones and tablets, but does not take effect on other device types.

**Since:** 26.0.0

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| pagePath | string | No | No | Path of the extension area page to be loaded into the system. The system will render the page. |
| storage | [LocalStorage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-localstorage) | No | Yes | Page-level UI state storage unit, which is used to pass the state attribute of the content specified by **pagePath**. |

#### Example

```
import { LiveViewCardExtensionAbility } from '@kit.LiveViewKit';
import { CardInfo } from '@hms.core.liveview.LiveViewCardExtensionAbility';
import { hilog } from '@kit.PerformanceAnalysisKit';

export default class LiveViewCardExtAbility extends LiveViewCardExtensionAbility {
  onRender(param: Record<string, string>): CardInfo {
    hilog.info(0x0000, 'LiveViewCardTag', 'LiveViewCardExtAbility onRender begin.');

    // Construct the parameters from param into LocalStorage to pass them to the page for usage.
    const storage = new LocalStorage(param);

    // Load the custom extension area page of the live view widget.
    return {
      pagePath: 'pages/LiveViewCardPage',
      storage: storage
    }
  }
}
```

```
@Entry({ useSharedStorage: true })
@Component
struct LiveViewCardPage {
  private storage: LocalStorage | undefined = this.getUIContext().getSharedLocalStorage();
  // Obtain the parameters passed in AbilityParameters.
  private words: string | undefined = this.storage?.get('words');

  // Parse and obtain the width, light/dark mode, and font color of the custom extension area of the live view widget.
  private contentWidth: string | undefined = this.storage?.get('ohos.extra.param.key.contentWidth');
  private colorMode: string | undefined = this.storage?.get('ohos.extra.param.key.colorMode');
  private fontColor: string | undefined = this.storage?.get('ohos.extra.param.key.fontColor');

  getFontColor(): string {
    // You can customize the font color based on the light/dark mode or use the default font color.
    let color = this.fontColor as string; // Default font color. If the default font color is used, delete the following colorMode-based check logic.
    // Customize the font color based on the value of colorMode.
    if (this.colorMode == 'dark') {
      // In dark mode, you can customize the font color based on service requirements. In the following example, the font color is red.
      color = '#FFFF3300';
    } else if (this.colorMode == 'light') {
      // In light mode, you can customize the font color based on your service requirements. In the following example, the font color is green.
      color = '#FF33CC66';
    }
    return color;
  }

  build() {
    Column() {
      Scroll() {
        Column() {
          Text(this.words)
            .fontColor(this.getFontColor())
        }
        .width(this.contentWidth)
      }
    }
  }
}
```

#### Appendix

The following table lists the APIs that **LiveViewCardExtensionAbility** is not allowed to call.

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
| Call Service Kit | [voipCall (In-App Call Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall) |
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
| Telephony Kit | [@ohos.telephony.call (Call)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call) [@ohos.telephony.data (Cellular Data)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-telephony-data) [@ohos.telephony.observer (Observer)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-observer) [@ohos.telephony.radio (Network Search)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-radio) [@ohos.telephony.sim (SIM Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim) [@ohos.telephony.sms (SMS)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sms) |
| User Authentication Kit | [@ohos.userIAM.userAuth (User Authentication)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth) |
| Vision Kit | [CardRecognition (Card Recognition Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-card-recognition) [DocumentScanner (Document Scanning Control)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-document-scanner) |
