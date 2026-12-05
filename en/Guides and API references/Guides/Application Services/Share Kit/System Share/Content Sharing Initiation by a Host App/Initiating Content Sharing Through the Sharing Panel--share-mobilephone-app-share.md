---
title: "Initiating Content Sharing Through the Sharing Panel"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-mobilephone-app-share
fileName: share-mobilephone-app-share
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Content Sharing Initiation by a Host App"
updated: "2026-12-02 11:49:32"
---
# Initiating Content Sharing Through the Sharing Panel

#### API Description

Table 1 Sharing APIs called by the host app

| Class | API | Description |
| --- | --- | --- |
| SharedData | [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#constructor)(record: [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord)) | SharedData constructor. |
| SharedData | [addRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#addrecord)(record: [SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord)): void | Adds a sharing record. |
| SharedData | [getRecords](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#getrecords)(): Array<[SharedRecord](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharedrecord)> | Obtains sharing records. |
| ShareController | [constructor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#constructor-1)(data: [SharedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#shareddata)) | ShareController constructor. |
| ShareController | [show](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#show)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), options: [ShareControllerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#sharecontrolleroptions)): Promise<void> | Displays the sharing panel. |
| ShareController | [on](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#ondismiss)(event: 'dismiss', callback: () => void): void | Registers a listener for sharing panel closing events. |
| ShareController | [off](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#offdismiss)(event: 'dismiss', callback: () => void): void | Unregisters a listener for sharing panel closing events. |

#### Development Procedure

The following table lists the reference for development in different sharing scenarios.

| Sharing Scenario | Reference |
| --- | --- |
| Sharing a link of App Linking to go to a specified in-app page | [Sharing a Link of App Linking to Go to a Specified In-app Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-link#sharing-a-link-of-app-linking-to-go-to-a-specified-in-app-page) |
| Sharing images | [Sharing Images](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-image) |
| Sharing videos | [Sharing Videos](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-video) |
| Sharing a common link to be opened using a browser | [Sharing a Common Link to Be Opened Using a Browser](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-link#sharing-a-common-link-to-be-opened-using-a-browser) |
| Sharing text | [Sharing Text](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-text) |

**On 2-in-1 devices, the position of the sharing panel can be configured.** See the following example:

1. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { systemShare } from '@kit.ShareKit';
  import { uniformTypeDescriptor as utd } from '@kit.ArkData';
  ```
2. Construct the data to be shared. You can add multiple sharing records.
  ```
  // Construct ShareData. You need to configure a valid data record.
  let data: systemShare.SharedData = new systemShare.SharedData({
    utd: utd.UniformDataType.PLAIN_TEXT,
    content: 'Hello HarmonyOS'
  });
  ```
3. Start the sharing panel, during which configure the display position or associated component ID of the sharing panel. The panel will be displayed in a pop-up window.
  ```
  // Build ShareController.
  let controller: systemShare.ShareController = new systemShare.ShareController(data);
  // Obtain the UIAbility context object.
  let uiContext: UIContext = this.getUIContext();
  let context: common.UIAbilityContext = uiContext.getHostContext() as common.UIAbilityContext;
  // Register a listener for sharing panel closing events.
  controller.on('dismiss', () => {
    console.info('Share panel closed');
    // The sharing ends and other services can be processed.
  });
  
  // Display the sharing panel.
  // Method 1: Configure the ID of the component associated with the sharing panel.
  controller.show(context, {
    anchor: 'shareButtonId'
  });
  // Method 2: Configure the display position coordinates of the sharing panel.
  controller.show(context, {
    anchor: {
      // (Mandatory) Window offset to the anchor.
      windowOffset: { x: 100, y: 100 },
      // (Optional) Width and height of the component. After the configuration, the component size will be calculated comprehensively.
      size: { width: 0, height: 0 }
    }
  });
  ```
