---
title: "Querying an App Shortcut"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-getshortcut
fileName: appgallery-productview-getshortcut
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Recommendation on AppGallery > App Shortcuts"
updated: "2026-12-02 11:49:29"
---
# Querying an App Shortcut

In versions 6.1.1(24) and later, the API for querying home screen shortcuts is available.

#### Use Cases

Querying app shortcuts allows the app to retrieve the list of all shortcuts pinned to the home screen. Users can view these shortcuts within the app and quickly locate a specific one. By periodically viewing and managing shortcuts, users can keep their home screen organized and efficient.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/kdCubIhsTeWwYRxvnrL2Gw/en-us_image_0000002800270224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=E386AF275B172007D109211B1C2DF5ACCF5FFAC647F42327AE55D20807DF2F33)

1. A user wants to query the shortcuts of the current app.
2. The app calls the [getPinShortcutInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagergetpinshortcutinfos) API to obtain the shortcut information.
3. AppGallery Kit returns the query result to the app.
4. The app sends the query result to the user.

#### Constraints

- The Recommendation on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The Recommendation on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Starting from version 6.0.2(22), it is also supported on TVs.

#### API Description

For details about these APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager).

| API | Description |
| --- | --- |
| [getPinShortcutInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagergetpinshortcutinfos)(): Promise<[PinShortcutInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#pinshortcutinfo)[]> | Queries the list of home screen shortcuts. |

#### Development Procedure

1. Import the **productViewManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the [getPinShortcutInfos](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagergetpinshortcutinfos) API to query the list of all home screen shortcuts of the current app.
  ```
  const GET_TAG: string = 'getPinShortcutInfos';
  // ...
  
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
  
                  Button('GetPinShortcutInfos')
                      .width('100%')
                      .onClick(() => {
                          try {
                              // Obtain the home screen shortcut information list through the getPinShortcutInfos API.
                              productViewManager.getPinShortcutInfos()
                                  .then((result: productViewManager.PinShortcutInfo[]) => {
                                      hilog.info(0x0001, GET_TAG, `getPinShortcutInfos success.`);
                                      this.getUIContext().getPromptAction().showToast({
                                          message: `getPinShortcutInfos result: ${JSON.stringify(result)}`,
                                          duration: 2000
                                      });
                                  }).catch((error: BusinessError) => {
                                  hilog.error(0x0001, GET_TAG,
                                      `getPinShortcutInfos error. code is ${error.code}, message is ${error.message}`);
                                  this.getUIContext().getPromptAction().showToast({
                                      message: JSON.stringify(error),
                                      duration: 2000
                                  });
                              })
                          } catch (err) {
                              hilog.error(0x0001, GET_TAG,
                                  `getPinShortcutInfos failed, code is ${err.code}, message is ${err.message}`);
                              this.getUIContext().getPromptAction().showToast({
                                  message: JSON.stringify(err),
                                  duration: 2000
                              });
                          }
                  }).margin({ top: 4 })
                  // ...
              }.padding({ left: 4, right: 4 })
          }
      }
  }
  ```
