---
title: "Displaying the App Details Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-loadproduct
fileName: appgallery-productview-loadproduct
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Recommendation on AppGallery"
updated: "2026-12-02 11:48:39"
---
# Displaying the App Details Page

#### Use Cases

You can call the [loadProduct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct) API in your app or embed a redirection link on a web page to directly redirect users to the app details page. This simplifies the app download process and increases the number of app downloads and user engagement.

If users open AppGallery from within an app to download recommended apps, the **loadProduct** method is recommended. If users open AppGallery from a web page, the [App Linking mode](#app-linking-mode) is recommended.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/2oJirpG0Rjiik8bao2HOaw/en-us_image_0000002828550185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=FECA195BE5DC9A6F3376282013732E967CE1D9D82CA99AE2B990A08F275AA00E)

1. A user initiates a request to access the app details page.
2. The app calls the [loadProduct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct) API of AppGallery Kit.
3. The relevant API of AppGallery Kit obtains the passed information and generates a page.
4. The generated page is displayed to the user.

#### Constraints

- The Recommendation on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The Recommendation on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Starting from version 6.0.2(22), it is also supported on TVs.

#### API Description

For details about these APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager).

| API | Description |
| --- | --- |
| [loadProduct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), want: [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want), callback?: [ProductViewCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewcallback)): void | Loads an app details page. |

#### Development Procedure

#### Calling the **loadProduct** API

1. Import the **productViewManager** module and related common modules.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  ```
2. Construct parameters of the app details page.
  ```
  const TAG: string = 'LoadProduct';
  
  @Entry
  @Component
  struct LoadProductView {
      build() {
          Column() {
              Button($r('app.string.load_product'))
                  .id('load_product')
                  .onClick(() => {
                      try {
                          const exposureData: productViewManager.SKExposure = {
                              adTechId: '20****e8',
                              campaignId: '123456',
                              destinationId: '10******',
                              mmpIds: ['2f****5', '2f7***5'],
                              serviceTag: '123***2',
                              nonce: '123***2',
                              timestamp: 1705536488,
                              signature: 'MEQCIEQlmZ****zKBSE8QnhLTIHZZZ****ZpRqRxHss65Ko****JgJKjdrWdkL****juEx2RmFS7da****ZRVZ8RyMyUXg=='
                          };
                          const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext
                          const wantParam: Want = {
                              parameters: {
                                  // Mandatory. Enter the name of the app package to be loaded, for example, com.huawei.hmsapp.books.
                                  bundleName: 'com.huawei.hmsapp.appgallery',
                                  // Optional. Pass the registered attribution source data to the app attribution service.
                                  skExposure: exposureData
                              }
                          };
                          const callback: productViewManager.ProductViewCallback = {
                              onError: (error: BusinessError) => {
                                hilog.error(0, 'TAG',
                                  `loadProduct onError.code is ${error.code}, message is ${error.message}`)
                              },
                              // Called when the app details page is successfully displayed.
                              onAppear: () => {
                                  hilog.info(0, 'TAG', `loadProduct onAppear.`);
                              },
                              // Called when the app details page is closed.
                              onDisappear: () => {
                                  hilog.info(0, 'TAG', `loadProduct onDisappear.`);
                              }
                          }
                          // ...
                      } catch (error) {
                          hilog.error(0, TAG,
                              `loadProduct failed. code is ${(error as BusinessError).code}, message is ${(error as
                                  BusinessError).message}`);
                      }
                  })
                  .width('100%')
                  .margin(16)
              // ...
          }
          .margin(16)
          .height('100%')
          .justifyContent(FlexAlign.Center)
      }
  }
  ```
3. Call [loadProduct](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct) by passing the parameters constructed in step 2.
  ```
  // Call the relevant API to load the page for adding an atomic service widget to the home screen.
  productViewManager.loadProduct(uiContext, wantParam, callback);
  ```

#### Deep Linking Mode

1. Construct a deep link by combining the base URL with **bundleName** (package name) of the app whose details page needs to be displayed. The format is as follows:
  ```
  // bundleName indicates the package name of the app whose details page needs to be displayed.
  uri: 'store://appgallery.huawei.com/app/detail?id=' + bundleName,
  ```
2. Call the [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability-2) method in your app to display the details page of the target app on AppGallery.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  // ...
  
  @Entry
  @Component
  struct LoadProductView {
      build() {
          Column() {
              // ...
              Button('deepLink')
                  .onClick(() => {
                      const context: common.UIAbilityContext =
                          this.getUIContext().getHostContext() as common.UIAbilityContext;
                      // Set the value of bundleName, for example, com.**.hmsapp.books.
                      const bundleName = 'xxxx';
                      let want: Want = {
                          action: 'ohos.want.action.appdetail', // Implicitly set action to ohos.want.action.appdetail.
                          // bundleName indicates the package name of the app whose details page needs to be displayed.
                          uri: 'store://appgallery.huawei.com/app/detail?id=' + bundleName,
                      };
                      context.startAbility(want).then(() => {
                          hilog.info(0x0001, 'TAG', 'Succeeded in starting Ability successfully.')
                      }).catch((error: BusinessError) => {
                          hilog.error(0x0001, 'TAG',
                              `Failed to startAbility.Code: ${error.code}, message is ${error.message}`);
                      });
                  })
                  .width('100%')
                  .margin(16)
              // ...
          }
          .margin(16)
          .height('100%')
          .justifyContent(FlexAlign.Center)
      }
  }
  ```
3. Use a deep link on a web page to display the details page of an app on AppGallery.
  ```
   <html lang="en">
     <head>
       <meta charset="UTF-8">
     </head>
     <body>
       <div>
         <button type="button" onclick="openDeepLink()">Display app details page</button>
       </div>
     </body>
   </html>
   <script>
     function openDeepLink() {
       window.open('store://appgallery.huawei.com/app/detail?id=com.xxxx.xxxx')
     }
   </script>
  ```

#### App Linking Mode

1. Construct a link of App Linking by combining the base URL with **bundleName** (package name) of the app whose details page needs to be displayed. The format is as follows:
  ```
  // Replace it with the actual redirection link.
  let link: string = '***://appgallery.huawei.com/app/detail?id=' + bundleName;
  ```
2. Call the [openLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API in an app to redirect users to a page specified by the link of App Linking.
  ```
  import { common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  // ...
  
  @Entry
  @Component
  struct LoadProductView {
      build() {
          Column() {
              // ...
              Button('appLink')
                  .onClick(() => {
                      let context: common.UIAbilityContext =
                          this.getUIContext().getHostContext() as common.UIAbilityContext;
                      // Configure different app package names to display details pages of different apps. For example, set bundleName to com.**.hmsapp.books.
                      let bundleName: string = 'com.**.hmsapp.books';
                      // Replace it with the actual redirection link.
                      let link: string = '***://appgallery.huawei.com/app/detail?id=' + bundleName;
                      // Display the app details page of the specified package name on AppGallery using App Linking as the preferred mode.
                      context.openLink(link, { appLinkingOnly: false })
                          .then(() => {
                              hilog.info(0x0001, 'TAG', 'openlink success.');
                          })
                          .catch((error: BusinessError) => {
                              hilog.error(0x0001, 'TAG',
                                  `openlink failed. Code: ${error.code}, message is ${error.message}`);
                          });
                  })
                  .width('100%')
                  .margin(16)
          }
          .margin(16)
          .height('100%')
          .justifyContent(FlexAlign.Center)
      }
  }
  ```
3. Open a link of App Linking on a web page.
  ```
    <html lang="en">
      <head>
        <meta charset="UTF-8">
        <title>Redirection example</title>
      </head>
      <body>
        <a href='https://appgallery.huawei.com/app/detail?id=bundleName'>App Linking redirection example</a>
      </body>
    </html>
  ```
