---
title: "Obtaining the Latest Image/Video Using RecentPhotoComponent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-guidelines-recentphoto
fileName: component-guidelines-recentphoto
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:28"
---
# Obtaining the Latest Image/Video Using RecentPhotoComponent

**RecentPhotoComponent** is a UI component that allows an application to access the latest image/video in the user directory without the required permission. This component grants the application only the read permission.

The following figure shows the UI effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/tFnCvoxRR3meIIb2_NRhzg/en-us_image_0000002800110106.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=08C9004DBBAE2509F0FE0B709C4993AE13902DD669C9F638E858A8844C7127C3)

#### How to Develop

1. Import modules.
  ```
  import { BaseItemInfo } from '@ohos.file.PhotoPickerComponent';
  import {
    PhotoSource,
    RecentPhotoComponent,
    RecentPhotoOptions,
    photoAccessHelper
  } from '@kit.MediaLibraryKit';
  ```
2. Create a **RecentPhotoOptions** instance.
  You can use **RecentPhotoOptions** to set the time period, file types, and source of the file to display. For details, see [RecentPhotoOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent#recentphotooptions).
  ```
  // Initialize RecentPhotoComponent.
  recentPhotoOptions: RecentPhotoOptions = new RecentPhotoOptions();
  ```
3. Initialize the **RecentPhotoOptions** instance.
  ```
  // Set the data type. IMAGE_VIDEO_TYPE (default value) indicates image and video; IMAGE_TYPE indicates image; VIDEO_TYPE indicates video; MOVING_PHOTO_IMAGE_TYPE indicates moving photo.
  this.recentPhotoOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
  
  // Set the time period of the latest image/video, in seconds. The value 0 means there is no time limit.
  this.recentPhotoOptions.period = 0;
  
  // Set the resource source. The value ALL indicates all resources; CAMERA indicates resources related to the camera; SCREENSHOT indicates screenshots.
  this.recentPhotoOptions.photoSource = PhotoSource.ALL;
  ```
4. Create a [RecentPhotoComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent#recentphotocomponent).
  ```
  RecentPhotoComponent({
      // Set recentPhotoOptions.
      recentPhotoOptions: this.recentPhotoOptions,
      
       /**
       * Callback to be invoked when the latest image/video is selected.
       * BaseItemInfo(uri, mimeType, width, height, size, duration)
       * If true is returned, the URL is granted with the permission and the latest image/video is displayed.
       */
      onRecentPhotoClick: (recentPhotoInfo: BaseItemInfo): boolean => this.onRecentPhotoClick(recentPhotoInfo),
  
      // Check whether the latest resource exists.
      onRecentPhotoCheckResult: (recentPhotoExists: boolean) => this.onReceiveCheckResult(recentPhotoExists),
  })
  ```
5. Implement related callbacks.
  Implement the **onReceiveCheckResult** callback to check whether the latest image/video exists. The logic for whether to display the latest image/video is executed only when **true** is returned.
  Implement the **onRecentPhotoClick** callback to return the image/video information in [BaseItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#baseiteminfo).
  ```
  // The URI is granted with the permission only when the return value is true.
  private onRecentPhotoClick(recentPhotoInfo: BaseItemInfo): boolean {
      if (!recentPhotoInfo) {
        return false;
      }
      return true;
    }
  
  private onReceiveCheckResult(recentPhotoExists: boolean): void {
      if (!recentPhotoExists) {
        console.info('not exist recent photo');
      }
      // If the latest image/video exists, implement the subsequent service logic, for example, whether to display RecentPhotoComponent.
   }
  ```

#### Sample Code

For details, see [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-recentphotocomponent#example).
