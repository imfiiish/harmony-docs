---
title: "Precautions for Code Development During Application Upgrade"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/code-precautions
fileName: code-precautions
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > Application Files > Application Data Backup and Restore > Adaptation Guide for Data Migration During Device Upgrade"
updated: "2026-12-02 11:52:01"
---
# Precautions for Code Development During Application Upgrade

#### Distinguishing the Upgrade and Clone Scenarios

You can override the **onRestoreEx** method in **BackupExtensionAbility** and use the reserved field **restoreInfo** to distinguish the upgrade scenario from the clone scenario. For details about how to use the onRestoreEx method, see [BackupExtensionAbility API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-backupextensionability#backupextensionability).

The sample code is as follows:

```
import { BackupExtensionAbility, BundleVersion } from '@kit.CoreFileKit';

const TAG = `BackupExtensionAbility`;

interface ErrorInfo {
  type: string,
  errorCode: number,
  errorInfo: string
}

interface DetailInfo {
  type: string,
  detail: string
}

export default class EntryBackupAbility extends BackupExtensionAbility {
  async onBackup() {
    console.info(TAG, 'onBackup ok');
  }

  async onRestoreEx(bundleVersion: BundleVersion, restoreInfo: string): Promise<string> {
    console.info(TAG, `onRestoreEx ok ${JSON.stringify(bundleVersion)}`);
    let errorInfo: ErrorInfo = {
      type: "ErrorInfo",
      errorCode: 0,
      errorInfo: "app diy error info"
    }
    if (bundleVersion.name.startsWith("0.0.0.0")){
      // Implement application data processing after the device is upgraded from HarmonyOS 4.x to HarmonyOS NEXT.
      // If asynchronous operations are involved, perform synchronous waiting.
      console.info(TAG, `HarmonyOS to HarmonyOS NEXT scenario`);

      // If no differentiated data processing is required in the upgrade scenario and clone scenario, skip this step.
      if (this.IsOtaScenario(restoreInfo)) {
        // Implement data processing specific to the scenario where the device is upgraded from HarmonyOS 4.x to HarmonyOS NEXT. If no special handling is required, skip this step.
        console.info(TAG, `Ota Scenario`)
      } else {
        // Implement data processing specific to the scenario where the data is cloned from HarmonyOS 4.x to HarmonyOS NEXT during device upgrade. If no special handling is required, skip this step.
        console.info(TAG, `Clone Scenario`)
      }
    } else {
      // Implement data processing after migration between HarmonyOS NEXT devices. If no special handling is required, leave empty as a stub implementation.
      // If asynchronous operations are involved, perform synchronous waiting.
      console.info(TAG, `Other scenario`);
    }
    return JSON.stringify(errorInfo);
  }

  /**
   * Check whether it is an upgrade scenario.
   * @param restoreInfo Parameter to be passed in the restore process. This field is reserved.
   * @returns If it is an upgrade scenario, true is returned. Otherwise, false is returned.
   */
  IsOtaScenario(restoreInfo: string): boolean {
    let details:Array<DetailInfo> = JSON.parse(restoreInfo);
    return details.some((detailInfo) => {
      // Condition for determining whether to upgrade the device from HarmonyOS 4.x to HarmonyOS NEXT/5.0.x.
      return detailInfo.type == 'isSameDevice' && detailInfo.detail == 'true';
    });
  }
}
```

#### Public Directory File URI Inheritance

#### Scenario Description

When an application runs in HarmonyOS 3.1 Release API 9 or an earlier version, you can record the URI or path of a file in the public media library for subsequent file access. After a device is upgraded from HarmonyOS to HarmonyOS NEXT, files in the public media library are migrated to the new location and directly inherited. The old URI or path recorded by the application cannot be used.

To solve this problem, the system provides the public directory file inheritance solution for data migration, which allows the application to convert the recorded URI or path of the HarmonyOS public media library file to the corresponding HarmonyOS NEXT public media library file URI or path and return the corresponding file type. When an application needs to access a file in the public media library in HarmonyOS NEXT, the converted URI or path of the HarmonyOS NEXT public media library file can be used to perform authorized access through the public media library API provided by HarmonyOS NEXT.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/aioHTr4uRmS-nnbxI6Np5Q/en-us_image_0000002800109674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=4BDE8A41CAFCEA3D59A04FE93506A87B5C528BE2F2ECF928F3B87C1E866CB432)

#### Code Implementation

The application calls the [convertFileUris()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-fileuriresult#convertfileuris) API of Scenario Fusion Kit to convert the recorded URI or path of the HarmonyOS public media library file into a URI or path that can be accessed by HarmonyOS NEXT and obtain the corresponding file type. For details about the media file type, see [Inheriting Media File Access Permissions After Device Upgrade](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-request-photouris-permission). For other types of files, see [Accessing Application Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access). For details about how to use the convertFileUris() API, see [File Path Conversion API](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-api-path-conversion).

During data migration, you can use this API to convert the URI or path of the HarmonyOS public media library file to the corresponding URI or path of the HarmonyOS NEXT public media library file and save the file URL or path for future use.
