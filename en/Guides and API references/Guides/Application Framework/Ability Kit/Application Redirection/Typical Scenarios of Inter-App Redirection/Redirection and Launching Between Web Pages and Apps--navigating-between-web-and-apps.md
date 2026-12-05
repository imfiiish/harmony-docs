---
title: "Redirection and Launching Between Web Pages and Apps"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/navigating-between-web-and-apps
fileName: navigating-between-web-and-apps
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection > Typical Scenarios of Inter-App Redirection"
updated: "2026-12-02 11:50:55"
---
# Redirection and Launching Between Web Pages and Apps

#### Overview

When ArkTS and ArkWeb are used for hybrid development, some pages in an app are developed using frontend capabilities and loaded via web components. In this scenario, pages loaded through ArkWeb may require redirecting to other pages, and the app may need to be launched from an ArkWeb page.

This section describes ArkWeb page redirection and app launch from the following aspects:

- Redirection Between ArkWeb and ArkTS Pages
- Redirecting from an ArkWeb Page to a Specified App
- Redirecting from an ArkWeb Page to an App of the Specified Type
- Redirecting from an ArkWeb Page to a System App Page

#### Redirection Between ArkWeb and ArkTS Pages

#### Redirection Between ArkWeb Pages

During hybrid app development, you can use the **a** tag provided by HTML to implement web page redirection on the frontend by changing the value of **href** to the target address for redirection.

```
<a href="www.example.com">Go to another page</a>
```

#### Redirecting from an ArkTS Page to an ArkWeb Page

During HarmonyOS app development, redirection between a web page and an ArkTS page may be required. For example, a list page may be developed with ArkTS, while the details page is developed as a web page and loaded via the web component in ArkTS, as the details page is designed merely for simple content display with no complex logic. In this scenario, the redirection from the list page to the details page constitutes the redirection from an ArkTS page to a web page. You only need to use the redirection capabilities provided by the route stack in the corresponding event callback of the ArkTS page. For details about how to use the **Navigation** component, please refer to [Component Navigation (Navigation)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation).

```
NavDestination() {
  Column() {
    Button($r('app.string.back_to_web_page'))
      .width('100%')
      .height(40)
      .onClick(() => {
        this.navPathStack.pop();
      })
  }
  // ...
}
```

#### Redirecting from an ArkWeb Page to an ArkTS Page

You may also need to implement the redirection from a web page to an ArkTS page. In the aforementioned scenario, if a user wants to return to the ArkTS page, it constitutes the redirection from a web page to an ArkTS page. The implementation procedure is as follows:

1. On the HTML page, use the **href** property of the **a** tag to customize the redirection link.
  ```
   <a class="function_item" href="arkts://pages/toOriginPage">Go to the ArkTS page</a>
  ```
  You can define the **href** value based on the service scenario. The **href** defined here is not used as the target address for **a** tag redirection. Instead, the redirection request is intercepted on the ArkTS side. When this link is detected, custom logic is executed.
2. On the web page, intercept the redirection in the [onLoadIntercept()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-events#onloadintercept10) callback. After the interception, implement page redirection through the route stack.
  ```
  Navigation(this.navPathStack) {
    Column() {
      Web({
        src: $rawfile(this.la == Constants.ENGLISH_LANGUAGE ? 'index_en.html' : 'index_cn.html'),
        controller: webviewController
      })
        .zoomAccess(false)
        .onLoadIntercept((event) => {
          const url: string = event.data.getRequestUrl();
          if (url === 'arkts://pages/toOriginPage') {
            this.navPathStack.pushPath({ name: Constants.ORIGIN_PAGE });
          }
          // ...
        })
    }
  }
  ```

#### Redirecting from an ArkWeb Page to a Specified App

You may use ArkWeb to implement certain pages in a HarmonyOS app. For the purpose of promotion or logic processing in other apps, your app may also need to launch other apps, for example, redirecting to a payment app complete a payment. In these scenarios, you need to know how to redirect to a specified app. You are advised to use either of the following solutions to redirect to a specified app:

1. Use Deep Linking to launch the app.
2. Use App Linking to launch the app.

Solution 1: Use Deep Linking.

1. Configure the **module.json5** file of the target app, ensure that **entities** contains **entity.system.browsable** and **actions** contains **ohos.want.action.viewData**, and then configure **uris**. **scheme**, **host**, **port**, and **path** can be customized. For details, please refer to the [uris description](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#skills).
  ```
  {
    "module": {
      // ...
      "abilities": [
        {
          // ...
          "skills": [
            // ...
            {
              "entities": [
                "entity.system.browsable"
              ],
              "actions": [
                "ohos.want.action.viewData"
              ],
              "uris": [
                {
                  "scheme": "appScheme",
                  "host": "www.test.com",
                  "port": "80",
                  "path": "path1"
                }
              ]
            }
          ]
        }
      ],
      // ...
    }
  }
  ```
2. Configure [querySchemes](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#tags-in-the-configuration-file) in the **module.json5** file of the caller to specify the URL schemes that allow the current app to perform redirection query.
  ```
  "querySchemes": [
    "appScheme"
  ],
  ```
3. Construct the complete **link** value based on the **uris** configuration of the target app. The assembly format is **scheme*://host:port/*path**. For example, the link corresponding to the preceding configuration is **appScheme://[www.test.com:80/path1](http://www.test.com:80/path1)**.
  ```
  const link: string = 'appScheme://www.test.com:80/path1';
  ```
4. Call the [canOpenLink()](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/canopenlink) API to check whether the link can be opened. You can customize the response logic for failure to open the link. In the following example, if the link cannot be opened, **true** is directly returned.
  ```
  if (!bundleManager.canOpenLink(link)) {
    return true;
  }
  ```
5. Configure the launch parameter [openLinkOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-openlinkoptions). In this configuration, you can pass parameters and set the **appLinkingOnly** property. The sample code is as follows:
  ```
  Navigation(this.navPathStack) {
    Column() {
      Web({
        src: $rawfile(this.la == Constants.ENGLISH_LANGUAGE ? 'index_en.html' : 'index_cn.html'),
        controller: webviewController
      })
        .zoomAccess(false)
        .onLoadIntercept((event) => {
          const url: string = event.data.getRequestUrl();
          // ...
          else if (url === 'third-party://pages/toThirdPage') {
            const link: string = 'appScheme://www.test.com:80/path1';
            try {
              if (!bundleManager.canOpenLink(link)) {
                return true;
              }
            } catch (error) {
              hilog.error(0x0000, 'testTag', 'canOpenLink failed, code = %{public}d, message = %{public}s',
                error.code, error.message);
            }
            this.context.openLink(link).then(() => {
              Logger.info('Succeeded in starting FuncAbility');
            }).catch((err: BusinessError) => {
              Logger.error(`Failed to start FuncAbility. Code is ${err.code}, message: ${err.message}`);
            });
          }
          // ...
        })
    }
  }
  ```

Solution 2: Use App Linking if you want users to access the content corresponding to the link regardless of whether the app has been installed. The app is preferentially opened to display the content when the app is installed, and the corresponding web page is displayed in a browser when the app is not installed. For details about how to configure App Linking, please refer to [Using App Linking for Application Redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-linking-startup). The following describes how to use App Linking for redirection on an ArkWeb page.

1. In the HTML file, set **href** of the **a** tag to the App Linking URL of the app to be redirected to. (The app must have been released on AppGallery.) The following uses VMALL on AppGallery as an example.
  ```
  <a class="function_item" href="https://appgallery.huawei.com/app/detail?id=com.huawei.hmos.vmall">Download from AppGallery</a>
  <a class="function_item" href="https://www.huawei.com">Open the app</a>
  ```
2. Leverage the built-in automatic adaptation for App Linking within the ArkWeb component. No interception logic is required. The default logic can be executed to open VAMLL on AppGallery.

1. The ArkWeb kernel has automatically adapted to App Linking. When an app integrated with the ArkWeb kernel accesses the App Linking URL of the target app in ArkWeb, the system automatically opens the app if it has been installed, or redirects to the corresponding web page if the app has not been installed. No special processing is required for the host app of ArkWeb.
2. If the link embedded in a web page is an App Linking URL, ensure that the domain name of the App Linking URL is different from that of the current web page. In other words, their host values cannot be the same. Otherwise, the system treats the request as an attempt to access a web page and will not launch the target app. Therefore, cross-domain processing is required in this scenario. You are advised to use a subdomain name to distinguish the App Linking URL from the link embedded in the HTML5 web page.
3. If a user enters an App Linking URL directly into the address bar of a browser, the automatic app launch logic will not be triggered. In this case, you need to embed logic on the web page to implement link redirection.
4. If you do not want to trigger the App Linking redirection logic and want to continue browsing within ArkWeb, you can intercept the corresponding App Linking URL in the onLoadIntercept() callback and manually load the web page content using loadUrl(). Note that a slash (/) will be automatically added to the end of the obtained link.
5. Users cannot open an app by entering an App Linking or Deep Linking URL into the address bar of a browser. Instead, you must leverage the redirection code (such as the a tag, window.open(), and window.location.href) on the web page.
6. Currently, HUAWEI Browser on HarmonyOS devices supports the preceding two types of URLs.
7. If the redirection using App Linking fails, the web app customized by you opens by default. Generally, a Go to the app store and download button is embedded in the web page. Currently, the redirection logic on HarmonyOS devices is different from that on other types of devices. Therefore, you need to distinguish the UA to identify HarmonyOS devices and customize the redirection experience on HarmonyOS devices. For details, please refer to How do I use User-Agent to identify different HarmonyOS devices?

**Figure 1** Web page display effect

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/G3QxXceQTOqF55hm74hyXA/en-us_image_0000002800268594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130412Z&HW-CC-Expire=31536000000&HW-CC-Sign=216D5C874159624248C5E7B08E681743759ACA316EF34E2926A018CD25F26751)

In summary, Deep Linking is applicable to redirection between installed apps. Its implementation is relatively simple, yet it delivers a poor user experience when no matching app exists. App Linking is suitable for scenarios where external links are used to access apps, such as social sharing and advertising, as well as use cases with high requirements on security and user experience. Compared with Deep Linking, App Linking introduces domain verification to enhance link security and reliability. Users can access content regardless of whether the target app is installed.

#### Redirecting from an ArkWeb Page to an App of the Specified Type

In some scenarios, multiple apps of the same type exist in the system, and you want users to select an app for handling the request based on their preferences. For example, a user receives an address, and there are multiple navigation apps in the system, and it is expected that the user selects their preferred app for navigation. For details about the implementation, please refer to [Overview of Starting an Application of the Specified Type](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/start-intent-panel). The following sample code demonstrates how the caller app launches a map and navigation app.

1. On an HTML page, use the **a** tag to specify the character string for launching a specified app.
  ```
  <a class="function_item" href="arkts://pullSpeciallyApp">Launch apps of a specified type</a>
  ```
2. In the web component, when the corresponding text is matched, perform the operation of launching apps of a specified type.
  ```
  Navigation(this.navPathStack) {
    Column() {
      Web({
        src: $rawfile('index.html'),
        controller: this.controller
      })
        .zoomAccess(false)
        .onLoadIntercept((event) => {
          const url: string = event.data.getRequestUrl();
          if (url === 'navigation://pages/toNavigation') {
            const wantParam: Record<string, Object> = {
              'sceneType': 1,
              'destinationLatitude': 32.060844,
              'destinationLongitude': 118.78315,
              'destinationName': 'xx City xx Road xx Number',
              'destinationPoiIds': {
                1: '111111111111',
                2: '222222222222'
              } as Record<number, string>,
              'originName': 'xx City xx Park',
              'originLatitude': 31.060844,
              'originLongitude': 120.78315,
              'originPoiIds': {
                1: '333333333333',
                2: '444444444444'
              } as Record<number, string>,
              'vehicleType': 0
            };
            const abilityStartCallback: common.AbilityStartCallback = {
              onError: (code: number, name: string, message: string) => {
                hilog.error(0x0000, 'testTag', 'onError code %{public}d, name: %{public}s, message: %{public}s',
                  code, name, message);
              }
            };
            this.context.startAbilityByType('navigation', wantParam, abilityStartCallback)
              .catch((err: BusinessError) => {
                hilog.error(0x0000, 'testTag', 'startAbilityByType failed, code = %{public}d, message = %{public}s',
                  err.code, err.message);
              });
          }
          // ...
        })
    }
  }
  ```

#### Redirecting from an ArkWeb Page to a System App Page

Launching a system app UI from an ArkWeb page is also a common scenario. For example, you may need to release images. The image upload UI has been implemented on the frontend and multi-device adaptation has been completed. You want to reuse this existing UI. However, you intend to move the logic for image selection and upload to the ArkTS side. The implementation procedure is as follows:

1. Configure the redirection URL on the web page. Using the **a** tag here does not mean that the HTML element for upload must the **a** tag; it is merely used as an example. Theoretically, you can use any HTML element to bind tap events and set the **window.location.href** property for page redirection.
  ```
  <a class="function_item" href="photo://pages/selectPhoto">Launch a system app</a>
  ```
2. Use the image picker provided by the system to select images and develop subsequent logic.
  ```
  Navigation(this.navPathStack) {
    Column() {
      Web({
        src: $rawfile('index.html'),
        controller: this.controller
      })
        .zoomAccess(false)
        .onLoadIntercept((event) => {
          const url: string = event.data.getRequestUrl();
          if (url === 'photo://pages/selectPhoto') {
            const photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
            photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE;
            photoSelectOptions.maxSelectNumber = 5;
            let uris: Array<string> = [];
            const photoViewPicker = new photoAccessHelper.PhotoViewPicker();
            photoViewPicker.select(photoSelectOptions)
              .then((photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
                uris = photoSelectResult.photoUris;
                console.info('photoViewPicker.select to file succeed and uris are:' + uris);
              })
              .catch((err: BusinessError) => {
                console.error(`Invoke photoViewPicker.select failed, code is ${err.code}, message is ${err.message}`);
              })
          }
          // ...
        })
    }
  }
  ```

For more methods of launching a system app, please refer to [Starting a System Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-app-startup).

#### Sample Code

- Implementing web redirection based on app launch capabilities
