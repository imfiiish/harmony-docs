---
title: "Inheriting Media File Access Permissions After Device Upgrade"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-request-photouris-permission
fileName: medialibrary-request-photouris-permission
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:29"
---
# Inheriting Media File Access Permissions After Device Upgrade

If an application, running on HarmonyOS 3.1 Release (API version 9) or earlier, has the permission to access images/videos and stores their paths or URIs within the application, it can access the images/videos in real-time when entering specific UIs.

However, after the device is upgraded to HarmonyOS 5.0.2 or later, the method for accessing media files changes. The application can no longer use the original paths or URIs to access these files. In addition, the new version does not allow applications to directly access media files by default. To regain access, the application must request the media file access permission from users. Once granted, the application can inherit the original permission.

This guide describes how to inherit the media file access permission after the upgrade.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/wjzUg0DOQdOU9VMkbCJf2Q/en-us_image_0000002800110108.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DDA83330D3C16259B3A341742498044E4DD0BD375DD79EE4A3A26C0AEABFC08)

Once the application is initiated or navigates to the corresponding UI, it obtains from the application data the URIs of media files that previously had permissions on HarmonyOS 3.1/4.0 and now require inherited permissions. It then calls the [convertFileUris()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-fileuriresult#convertfileuris) API of Scenario Fusion Kit to obtain the URIs accessible on HarmonyOS 5.0. Following this, it calls the [requestPhotoUrisReadPermission()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#requestphotourisreadpermission14) API of Media Library Kit, passing the URIs of the media files that need the inherited access permission, to launch the authorization page. On the authorization page, image/video thumbnails are displayed based on the input URIs. Users can select the desired images/videos and grant permission, thereby enabling the application to access these files.

The following figure shows the effect on the UI.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4f/v3/oCdX10n1RpGrBZd94se2NQ/en-us_image_0000002828550003.png?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=93FC63FFA5564E5F2AEDF460195393692B1080B46A2BC14263E065F3725CF23E)

#### How to Develop

This section describes how to call the [requestPhotoUrisReadPermission()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#requestphotourisreadpermission14) API of Media Library Kit. In this API, enter the URIs of the media files that need the inherited access permission and launch the authorization page.

For details about how to call the [convertFileUris()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-fileuriresult#convertfileuris) API of Scenario Fusion Kit to obtain the URIs accessible on HarmonyOS 5.0, see [Public Directory File URI Inheritance](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/code-precautions#public-directory-file-uri-inheritance).

1. Import the modules.
  ```
  import { photoAccessHelper } from '@kit.MediaLibraryKit';
  ```
2. Initialize the input URIs.
  ```
  // Used for the interface class instance during initialization.
  // Obtain the context from the component and ensure that the return value of this.getUiContext().getHostContext() is UIAbilityContext.
  import { common } from '@kit.AbilityKit';
  let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  let phAccessHelper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
  ```
3. Initialize the input URIs and assign a value.
  ```
  private uris: Array<string> = new Array<string>();
  // Enter the URIs to be authorized.
  this.uris = [];
  ```
4. Open the authorization page.
  ```
  try {
    phAccessHelper.requestPhotoUrisReadPermission(uri).then((result: Array<string>) => {
      console.info("requestPhotoUrisReadPermission, result = " + JSON.stringify(result));
      if (result) {
        // The URIs authorized are returned.
      } else {
        // Handle authorization failures.
      }
    })
  } catch(error) {
    console.error("requestPhotoUrisReadPermission error: " + JSON.stringify(error));
  }
  ```

#### Sample Code

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { common } from '@kit.AbilityKit';
@Entry
@Component
struct Index{
  private uris: Array<string> = new Array<string>();

  build() {
    Row() {
      Column() {
        Button("Trigger authorization").width('100%').height('10%').margin({top: 150})
          .onClick(()=>{
            // Enter the URIs to be authorized.
            this.uris = [];
            let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            let phAccessHelper: photoAccessHelper.PhotoAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
            try {
              phAccessHelper.requestPhotoUrisReadPermission(this.uris).then((result: Array<string>) => {
                console.info("requestPhotoUrisReadPermission, result = " + JSON.stringify(result));
                if (result) {
                  // The URIs authorized are returned.
                } else {
                  // Handle authorization failures.
                }
              })
            } catch(error) {
              console.error("requestPhotoUrisReadPermission error: " + JSON.stringify(error));
            }
          })
      }
      .width('100%')
    }
    .height('100%')
  }
}
```
