---
title: "Adding an Atomic Service Widget to the Home Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-loadservice
fileName: appgallery-productview-loadservice
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Recommendation on AppGallery"
updated: "2026-12-02 11:48:27"
---
# Adding an Atomic Service Widget to the Home Screen

#### Use Cases

To quickly access and manage atomic service widgets, users can add frequently used widgets to the home screen. Your app can call the [loadService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadservice) API provided by AppGallery Kit to load a page, on which users can tap the **Add to home screen** button to add an atomic service widget to the home screen.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/pjck2VuRS0G0z1Gkavg3Wg/en-us_image_0000002828550185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=D139267651681ADF798554D0030CADE9FA3D693F2F00AF3387ED56C75E43B56F)

1. A user requests the function of adding an atomic service widget to the home screen.
2. The app calls the [loadService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadservice) API of AppGallery Kit.
3. The relevant API of AppGallery Kit obtains the passed information and generates a page.
4. The generated page is displayed to the user. Then the user can tap the **Add to home screen** button to add an atomic service widget to the home screen.

#### Constraints

- The Recommendation on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The Recommendation on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Support for TVs is available starting from 6.0.2(22), and for cars starting from API version 26.0.1.

#### API Description

For details about these APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager).

| API | Description |
| --- | --- |
| [loadService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadservice)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), want: [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want), callback?: [ServiceViewCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#serviceviewcallback)): void | Loads a page for adding an atomic service widget to the home screen. |

#### Development Procedure

1. Import the **productViewManager** module and related common modules.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  ```
2. Construct atomic service widget parameters.
  ```
  const TAG: string = 'LoadService';
  
  @Entry
  @Component
  struct LoadServiceView {
      context = this.getUIContext().getHostContext() as common.UIAbilityContext;
  
      build() {
          Column() {
              Button($r('app.string.load_service'))
                  .id('load_service')
                  .onClick(() => {
                      try {
                          const request: Want = {
                            // Enter the link for adding an atomic service widget to the home screen.
                            uri: 'store://******'
                          };
  
                          const callback: productViewManager.ServiceViewCallback = {
                              // Receive the result of adding an atomic service widget to the home screen.
                              onReceive: (data: productViewManager.ServiceViewReceiveData) => {
                                  hilog.info(0, TAG,
                                      `loadService onReceive.result is ${data.result}, msg is ${data.msg}, formInfo is ${JSON.stringify(
                                          data.formInfo)}`);
                              },
                              onError: (error: BusinessError) => {
                                  hilog.error(0, TAG,
                                      `loadService onError.code is ${error.code}, message is ${error.message}`)
                              },
                              // Callback called when the page for adding an atomic service widget to the home screen is successfully displayed.
                              onAppear: () => {
                                  hilog.info(0, TAG, `loadService onAppear.`);
                              },
                              // Callback called when the page for adding an atomic service widget to the home screen is closed.
                              onDisappear: () => {
                                  hilog.info(0, TAG, `loadService onDisappear.`);
                              }
                          };
  
                          // ...
                      } catch (error) {
                          hilog.error(0, TAG,
                              `loadService failed.code is ${(error as BusinessError).code}, message is ${(error as
                                  BusinessError).message}`);
                      }
                  })
                  .width('100%')
  
          }
          .margin(16)
          .height('100%')
          .justifyContent(FlexAlign.Center)
      }
  }
  ```
3. Call [productViewManager.loadService](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadservice) by passing the parameters constructed in step 2.
  ```
  // Call the relevant API to load the page for adding an atomic service widget to the home screen.
  productViewManager.loadService(this.context, request, callback);
  ```
