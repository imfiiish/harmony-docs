---
title: "Deleting an App Shortcut"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-removeshortcut
fileName: appgallery-productview-removeshortcut
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Recommendation on AppGallery > App Shortcuts"
updated: "2026-12-02 11:49:33"
---
# Deleting an App Shortcut

In 6.1.1(24) and later versions, the API for deleting a home screen shortcut is added.

#### Use Cases

When an app's home screen shortcut feature changes, or when a user wants to remove a shortcut that is no longer needed, the app can call the [removePinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerremovepinshortcut) API to delete the home screen shortcut.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/s1dRhzm7Qry0ryaceZpc8w/en-us_image_0000002800110292.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=059C036905CBD69C957CFC63B7DAB8A781A8817B90CBB245F25912C4D635A6AF)

1. A user wants to delete a home screen shortcut.
2. The app calls the [removePinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerremovepinshortcut) API to delete the shortcut.
3. AppGallery Kit displays a confirmation pop-up in the app.
4. The user confirms whether to delete the shortcut.

#### Constraints

- The Recommendation on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The Recommendation on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Starting from version 6.0.2(22), it is also supported on TVs.

#### API Description

For details about these APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager).

| API | Description |
| --- | --- |
| [removePinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerremovepinshortcut)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), shortcutId: string): Promise<void> | Deletes a shortcut from the home screen. |

#### Preparations

#### (Optional) Requesting the Permission for Silent Deletion of a Home Screen Shortcut

If your app has its own deletion confirmation pop-up and prompts the user to confirm the deletion of a home screen shortcut within that pop-up, you can request the silent deletion permission to delete the shortcut without displaying the system confirmation pop-up.

1. Sign in to AppGallery Connect and click **Development and services**.
2. Find your project in the project list and click the app for which you want to request the permission for silent deletion of a home screen shortcut.
3. On the **Manage open capabilities** page, click the **Request** button next to **Silentlydeletedesktopshortcuts**.
4. In the **New request** window that is displayed, enter the request information and click **Submit**. **Request reason**: Mandatory. Provide an introduction to the app and its usage scenario, with a maximum of 256 characters. **Attachment**: Mandatory. Upload a screen recording that demonstrates how the app uses this permission. The screen recording must show the app's own pop-up that prompts the user to confirm the deletion of a home screen shortcut. Only one attachment can be uploaded, and the size cannot exceed 500 MB. An attachment can be a Word file, Excel file, image, video, or compressed package.
5. On the **Manage open capabilities** page displayed, the original **Request** button changes to **Requesting**. You will receive the request result in one to three working days.
6. After the request is approved, the interaction center will send a notification to you, and **Requesting** will change to a dimmed **Request** button.
7. After the request is approved, select **Silentlydeletedesktopshortcuts** and click **Save** in the upper right corner. After completing the preceding operations, your app has successfully integrated the required capability.

#### Development Procedure

1. Import the **productViewManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [removePinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerremovepinshortcut) API to delete the home screen shortcut.
  ```
  const REMOVE_TAG: string = 'removePinShortcut';
  
  @Entry
  @Component
  @Preview
  struct Index {
      scroller: Scroller = new Scroller();
      tid: string = '';
  
      build() {
          Scroll(this.scroller) {
              Column() {
                  // ...
                  Button('removePinShortcut')
                      .width('100%')
                      .onClick(() => {
                          try {
                              const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
                              const shortcutId = 'xxx'; // Obtain the value through the checkPinShortcutPermitted API.
                              productViewManager.removePinShortcut(uiContext, shortcutId)
                                  .then(() => {
                                      hilog.info(0x0001, REMOVE_TAG, `removePinShortcut success.`);
                                  }).catch((error: BusinessError) => {
                                  hilog.error(0x0001, REMOVE_TAG,
                                      `removePinShortcut error. code is ${error.code}, message is ${error.message}`);
                                  // ...
                              })
                          } catch (err) {
                              hilog.error(0x0001, REMOVE_TAG,
                                  `removePinShortcut failed, code is ${err.code}, message is ${err.message}`);
                              // ...
                          }
                      }).margin({ top: 4 })
              }.padding({ left: 4, right: 4 })
          }
      }
  }
  ```
