---
title: "Dynamically Switching App Icons"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-appinfo-use
fileName: appgallery-appinfo-use
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Icon Management Service"
updated: "2026-12-02 11:48:40"
---
# Dynamically Switching App Icons

AppGallery Kit enables apps to query custom icon information, switch to a custom icon, and revert to the default icon.

5.0.3(15) and later versions support dynamic icon switching.

#### Use Cases

- Querying information about custom icons
  Query information about available custom icons in your app.
- Switching to a custom icon
  Select an available custom icon that will be used by your app.
- Reverting to the default icon
  Stop using the selected custom icon and revert to the default icon.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/be/v3/ETYQ-dPhSnKdjRngoXFL3w/en-us_image_0000002800110306.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=26E90AFDE5708E4F3D359D2AA9616C2334ABAE91F6C2BC57F8E78FFAB96E5BD7)

#### Querying Information About Custom Icons

1. A user requests to query information about available custom icons.
2. The app calls the **queryDynamicIcons** API to obtain information about custom icons.
3. The API returns information about the custom icons to your app.
4. Your app returns the result to the user.

#### Switching to a Custom Icon

1. A user requests to switch to a custom icon.
2. The app calls the **selectDynamicIcon** API to switch to a custom icon.
3. The API returns the selection result to your app.
4. Your app returns the result to the user.

#### Reverting to the Default Icon

1. A user requests to revert to the default icon.
2. The app calls the **disableDynamicIcon** API to disable the custom icon.
3. The API returns the result to your app.
4. Your app returns the result to the user.

#### Constraints

- The icon management service does not support the Emulator. Use a real device for debugging.
- The icon management service is supported on phones, tablets, and PCs/2-in-1 devices. Support for wearables is available starting from 5.1.1(18), and for TVs starting from 5.1.1(19).

#### API Description

The icon management service provides the following APIs. For details, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager).

| API | Description |
| --- | --- |
| [queryDynamicIcons](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerquerydynamicicons)(): Promise<[DynamicIconInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#dynamiciconinfo)[]> | Queries information about custom icons. |
| [selectDynamicIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerselectdynamicicon)(iconId: string): Promise<void> | Switches to a custom icon. |
| [disableDynamicIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerdisabledynamicicon)(): Promise<void> | Disables a custom icon and reverts to the default icon. |

From version 6.0.0(20), the **selectDynamicIcon** API can return error code 1006800013.

#### Development Procedure

#### Querying Information About Custom Icons

1. Import the **appInfoManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [queryDynamicIcons](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerquerydynamicicons) API to obtain information about custom icons.
  ```
  try {
      appInfoManager.queryDynamicIcons().then((iconInfos: appInfoManager.DynamicIconInfo[]) => {
          hilog.info(0, TAG, `queryDynamicIcons success. iconInfos: ${JSON.stringify(iconInfos)}`);
          // ...
      }).catch((error: BusinessError) => {
          hilog.error(0, TAG,
              `queryDynamicIcons failed, code: ${error.code}, exception message: ${error.message}`);
          // ...
      })
  } catch (error) {
      hilog.error(0, TAG,
          `queryDynamicIcons exception, code: ${error.code}, exception message: ${error.message}`);
      // ...
  }
  ```

#### Switching to a Custom Icon

1. Import the **appInfoManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [selectDynamicIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerselectdynamicicon) API to switch to a custom icon.
  ```
  public selectDynamicIcon(iconId: string) {
      try {
          appInfoManager.selectDynamicIcon(iconId).then(() => {
              hilog.info(0, TAG, `selectDynamicIcon success. iconId: ${iconId}`);
              // ...
          }).catch((error: BusinessError) => {
              hilog.error(0, TAG,
                  `selectDynamicIcon failed, code: ${error.code}, exception message: ${error.message}`);
              // ...
          });
      } catch (error) {
          hilog.error(0, TAG,
              `selectDynamicIcon exception, code: ${error.code}, exception message: ${error.message}`);
          // ...
      }
  }
  ```

#### Reverting to the Default Icon

1. Import the **appInfoManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { appInfoManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [disableDynamicIcon](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-appinfomanager#appinfomanagerdisabledynamicicon) API to revert to the default icon.
  ```
  try {
      appInfoManager.disableDynamicIcon().then(() => {
          hilog.info(0, TAG, `disableDynamicIcon success.`);
          // ...
      }).catch((error: BusinessError) => {
          hilog.error(0, TAG,
              `disableDynamicIcon failed, code: ${error.code}, exception message: ${error.message}`);
          // ...
      });
  } catch (error) {
      hilog.error(0, TAG,
          `disableDynamicIcon exception, code: ${error.code}, exception message: ${error.message}`);
      // ...
  }
  ```
