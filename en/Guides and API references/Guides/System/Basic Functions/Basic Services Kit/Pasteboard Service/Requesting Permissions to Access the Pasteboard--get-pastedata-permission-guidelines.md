---
title: "Requesting Permissions to Access the Pasteboard"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/get-pastedata-permission-guidelines
fileName: get-pastedata-permission-guidelines
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Pasteboard Service"
updated: "2026-12-02 11:52:58"
---
# Requesting Permissions to Access the Pasteboard

#### Overview

In API version 12 and later, permission control is added to the pasteboard reading API to enhance user privacy protection.

Related APIs:

| Name | Description |
| --- | --- |
| [getData(callback: AsyncCallback<PasteData>): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getdata9) | Reads a **PasteData** object from the pasteboard. This API uses an asynchronous callback to return the result. |
| [getData(): Promise<PasteData>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getdata9-1) | Reads a **PasteData** object from the pasteboard. This API uses a promise to return the result. |
| [getDataSync(): PasteData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getdatasync11) | Reads the system clipboard content. This API is a synchronous interface. |
| [getUnifiedData(): Promise<unifiedDataChannel.UnifiedData>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getunifieddata12) | Reads the data of a unified data object from the system pasteboard. |
| [getUnifiedDataSync(): unifiedDataChannel.UnifiedData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getunifieddatasync12) | Reads the data of a unified data object from the system pasteboard. This API returns the result synchronously. |
| [OH_UdmfData* OH_Pasteboard_GetData (OH_Pasteboard *pasteboard, int *status)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-pasteboard-h#oh_pasteboard_getdata) | Obtains data from the pasteboard. |
| [getDataWithProgress(params: GetDataParams): Promise<PasteData>](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getdatawithprogress15) | Obtains the pasteboard data and paste progress. This API uses a promise to return the result. Folders cannot be copied. |
| [OH_UdmfData* OH_Pasteboard_GetDataWithProgress(OH_Pasteboard* pasteboard, Pasteboard_GetDataParams* params, int* status)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-pasteboard-h#oh_pasteboard_getdatawithprogress) | Obtains the pasteboard data and paste progress. Folders cannot be copied. |

Before applying for the clipboard permission, determine in advance whether the clipboard content contains the data required by your application. For example, use hasData to check whether data exists, hasDataType/getMimeTypes to check whether the required type exists, and getChangeCount to check whether the data has changed. For details, see [Optimizing Pasteboard Dialog Box Adaptation](#optimizing-pasteboard-dialog-box-adaptation).

#### Accessing Pasteboard Content

Applications can access the pasteboard content in either of the following ways:

- Using security components
  Applications that use [PasteButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pastebutton) can access the pasteboard content without the need to request permissions.
  Applications that use the security components can access the pasteboard content without any adaptation.
- Requesting the ohos.permission.READ_PASTEBOARD permission
  This is a restricted user_grant permission. After an application that uses custom components requests this permission, the application can access the pasteboard content with user authorization.
  How to request permissions:

1. Check whether the application meets the requirements for requesting the permission according to the READ_PASTEBOARD description.
2. Request a release profile in AGC, which will be used for configuring application signing information.
3. Declare the permission in the module.json5 file.
4. Request user authorization in a dialog box.

#### Optimizing Pasteboard Dialog Box Adaptation

Before requesting the pasteboard permission, an application needs to check whether the pasteboard contains the required data to avoid invalid dialog boxes.

- Use [hasData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#hasdata9) to check whether the pasteboard contains data. If no data is contained, the application does not access the pasteboard.
- Use [hasDataType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#hasdatatype11) or [getMimeTypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getmimetypes14) to check whether the pasteboard contains the data types supported by the application. If no supported data type is contained, the application does not access the pasteboard.
- Use [getChangeCount](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#getchangecount18) to obtain the number of pasteboard content changes and compare it with the number of changes queried when the pasteboard is read last time. If the numbers are the same, the pasteboard content does not change and the application does not access the pasteboard.
- Use [detectPatterns](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#detectpatterns13) to detect patterns on the local pasteboard. If the application password does not match the pattern, the application does not access the pasteboard. If the application password matches the pattern, it is recommended that the application use [clearData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pasteboard#cleardata9) to clear the password in the pasteboard.

#### Sample Code

```
import { BusinessError, pasteboard } from '@kit.BasicServicesKit';
import { abilityAccessCtrl, common, Permissions } from '@kit.AbilityKit';
import { preferences } from '@kit.ArkData';
import { hilog } from '@kit.PerformanceAnalysisKit';

const permissions: Permissions[] = ['ohos.permission.READ_PASTEBOARD'];
const systemPasteboard: pasteboard.SystemPasteboard = pasteboard.getSystemPasteboard();
const patterns: pasteboard.Pattern[] = [pasteboard.Pattern.URL, pasteboard.Pattern.EMAIL_ADDRESS];
let dataPreferences: preferences.Preferences | null = null;
// ...
async function isNeedGetPermissionFromUser(): Promise<boolean> {
  try {
    let hasData: boolean = await systemPasteboard.hasData();
    if (!hasData) {
      // Pasteboard does not have data. No permission is required.
      return false;
    }
    // Obtain the number of content changes in the pasteboard.
    let result: number = systemPasteboard.getChangeCount();
    hilog.info(0xFF00, '[Sample_pasteboard]', `Succeeded in getting the ChangeCount. Result: ${result}`);
    // Read the value of changeCount stored last time from Preferences.
    let storedChangeCount: number = dataPreferences ? Number(dataPreferences.getSync('pasteboardChangeCount', 0)) : 0;
    if (result === storedChangeCount) {
      // The pasteboard data does not change. No permission is required.
      return false;
    }
  } catch (err) {
    hilog.error(0xFF00, '[Sample_pasteboard]', `Failed to get the ChangeCount. Cause: ${err.message}`);
    return false;
  };

  // Check whether the pasteboard contains the data type required by the application.
  try {
    // (Optional) Check whether the data type required by the application exists.
    let result: boolean = systemPasteboard.hasDataType(pasteboard.MIMETYPE_TEXT_PLAIN);
    hilog.info(0xFF00, '[Sample_pasteboard]', `Succeeded in checking the DataType. Result: ${result}`);
    if (!result) {
      // The pasteboard does not contain the data type required by the application. No permission is required.
      return false;
    }
    // (Optional) If the copied contents contain passwords or other special contents, use detectPatterns to filter out the unwanted contents.
    let data: pasteboard.Pattern[] = await systemPasteboard.detectPatterns(patterns);
    if (!patterns.every(p => data.includes(p))) {
      hilog.info(0xFF00, '[Sample_pasteboard]', 'Not all needed patterns detected, no need to get data.');
      return false;
    }
  } catch (err) {
    hilog.error(0xFF00, '[Sample_pasteboard]', `Failed to check the DataType. Cause: ${err.message}`);
    return false;
  };
  return true;
}

@Entry
@Component
struct Index {
  // ...

  build() {
    Row() {
      Column() {
        // ...
        Button('Paste')
          // ...
          .onClick(async () => {
            const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
            let needPermission: boolean = false;
            try {
              needPermission = await isNeedGetPermissionFromUser();
            } catch (err) {
              hilog.error(0xFF00, '[Sample_pasteboard]', `Failed to check permission. Cause: ${err.message}`);
            }
            if (!needPermission) {
              hilog.info(0xFF00, '[Sample_pasteboard]', 'No need to bring up the permission pop-up window');
              return;
            }
            let atManager: abilityAccessCtrl.AtManager = abilityAccessCtrl.createAtManager();
            // requestPermissionsFromUser determines the authorization status of the permission to decide whether to show a pop-up.
            try {
              let data = await atManager.requestPermissionsFromUser(context, permissions);
              let grantStatus: number[] = data.authResults;

              let allGranted: boolean = grantStatus.some(status => status === 0);
              if (!allGranted) {
                // The user denies authorization. Prompt the user that authorization is required to access the current page, and guide the user to enable the corresponding permission in system settings.
                hilog.error(0xFF00, '[Sample_pasteboard]', 'All permissions denied');
                return;
              }
              // Authorization is successful.
            } catch (err) {
              hilog.error(0xFF00, '[Sample_pasteboard]', 'Failed to request permissions from user.');
              return;
            }
            // The user grants authorization. Use the get operation to read clipboard content.
            // ...
            // Execute the password determination logic. If it is the application's own password, use clearData to clear clipboard password content after obtaining the data.
            try {
              await systemPasteboard.clearData();
              hilog.info(0xFF00, '[Sample_pasteboard]', 'Succeeded in clearing the pasteboard.');
            } catch (err) {
              hilog.error(0xFF00, '[Sample_pasteboard]', `Failed to clear the pasteboard. Cause: ${err.message}`);
            }
            try {
              // Obtain the current ChangeCount.
              let currentChangeCount: number = systemPasteboard.getChangeCount();
              hilog.info(0xFF00, '[Sample_pasteboard]', `Current ChangeCount: ${currentChangeCount}`);
              // Update ChangeCount in Preferences.
              if (dataPreferences) {
                dataPreferences.putSync('pasteboardChangeCount', currentChangeCount);
                dataPreferences.flushSync(); // Ensure data is written to persistent storage.
                hilog.info(0xFF00, '[Sample_pasteboard]', `ChangeCount has been updated to: ${currentChangeCount}`);
              }
            } catch (err) {
              hilog.error(0xFF00, '[Sample_pasteboard]', `Failed to update ChangeCount. Cause: ${err.message}`);
            }
          })
        // ...
      }
      // ...
    }
    // ...
  }
}
```
