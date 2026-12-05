---
title: "appInfoManager (App Metadata Management Service)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager
fileName: appgallery-appinfomanager
lang: en
section: "Guides and API references > API references > Application Services > AppGallery Kit > ArkTS APIs"
updated: "2026-12-02 11:55:06"
---
# appInfoManager (App Metadata Management Service)

This module provides functions for querying information about custom icons, selecting custom icons, and disabling custom icons.

Exceptions need to be captured when an API is called.

**Since:** 5.0.3(15)

#### Modules to Import

```
import { appInfoManager } from '@kit.AppGalleryKit';
```

#### DynamicIconInfo

Information about a custom icon.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.AppInfoManager

**Since:** 5.0.3(15)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| iconUrl | string | Yes | No | URL of the custom icon. |
| iconId | string | Yes | No | ID of the custom icon. |
| enabled | boolean | Yes | No | Indicates whether the custom icon is in use. **true**: yes; **false**: no. |

#### appInfoManager.queryDynamicIcons

queryDynamicIcons(): Promise<DynamicIconInfo[]>

Queries information about a custom icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.AppInfoManager

**Since:** 5.0.3(15)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[DynamicIconInfo](#dynamiciconinfo)[]> | Promise used to return information about the custom icon. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 1006800001 | The specified service extension connect failed. |
| 1006800009 | System internal error. |
| 1006800010 | No dynamic icon data. |

**Example:**

```
import { appInfoManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

const TAG: string = 'dynamicIconManager';

@Entry
@Component
@Preview
struct DynamicIconPage {

  scroller: Scroller = new Scroller();
  @State dynamicIconInfos: appInfoManager.DynamicIconInfo[] = [];
  @State message: string = '';

  private queryDynamicIcon() {
    try {
      hilog.info(0, TAG, `queryDynamicIcon start.`);
      // Query information about a custom icon and return the result.
      appInfoManager.queryDynamicIcons().then((iconInfos: appInfoManager.DynamicIconInfo[]) => {
        hilog.info(0, TAG, `queryDynamicIcons success. iconInfos: ${JSON.stringify(iconInfos)}`);
        this.dynamicIconInfos = iconInfos;
        this.message = JSON.stringify(iconInfos);
      }).catch((error: BusinessError) => {
        this.message = `queryDynamicIcon failed: ${JSON.stringify(error)}`;
        hilog.error(0, TAG,
          `queryDynamicIcons failed, code: ${error.code}, exception message: ${error.message}`);
      })
    } catch (error) {
      this.message = `queryDynamicIcon exception: ${JSON.stringify(error)}`;
      hilog.error(0, TAG,
        `queryDynamicIcons exception, code: ${error.code}, exception message: ${error.message}`);
    }
  }

  build() {
    Scroll(this.scroller) {
      Column() {
        Row() {
          Button("queryDynamicIcons").onClick(() => {
            this.queryDynamicIcon();
          }).margin({ top: 4, bottom: 4 })
        }
      }
    }
  }
}
```

#### appInfoManager.selectDynamicIcon

selectDynamicIcon(iconId: string): Promise<void>

Selects a custom icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.AppInfoManager

**Since:** 5.0.3(15)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| iconId | string | Yes | ID of the custom icon. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 401 | Parameter error. |
| 1006800009 | System internal error. |
| 1006800011 | Select dynamic icon failed. |
| 1006800013 | Failed to switch to the custom icon because a custom theme icon is currently in use. Applicable versions: 6.0.0(20)+ |

**Example:**

```
import { appInfoManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  let iconId: string = 'iconId';
  appInfoManager.selectDynamicIcon(iconId).then(() => {
      hilog.info(0, 'TAG', "Succeeded in selecting dynamic icon");
  }).catch((error: BusinessError) => {
    hilog.error(0, 'TAG', "selectDynamicIcon failed, code: " + error.code + ", exception message: " + error.message);
  });
} catch (error) {
  hilog.error(0, 'TAG', "selectDynamicIcon exception code: " + error.code + ", exception message: " + error.message);
}
```

#### appInfoManager.disableDynamicIcon

disableDynamicIcon(): Promise<void>

Disables the custom icon and uses the default icon. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.AppGalleryService.AppInfoManager

**Since:** 5.0.3(15)

**Returns:**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-appgallery).

| Error Code | Error Message |
| --- | --- |
| 1006800009 | System internal error. |
| 1006800012 | Disable dynamic icon failed. |

**Example:**

```
import { appInfoManager } from '@kit.AppGalleryKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { BusinessError } from '@kit.BasicServicesKit';

try {
  appInfoManager.disableDynamicIcon().then(() => {
      hilog.info(0, 'TAG', "Succeeded in disabling dynamic icon");
  }).catch((error: BusinessError) => {
    hilog.error(0, 'TAG', "disableDynamicIcon failed, code: " + error.code + ", exception message: " + error.message);
  });
} catch (error) {
  hilog.error(0, 'TAG', "disableDynamicIcon exception code: " + error.code + ", exception message: " + error.message);
}
```
