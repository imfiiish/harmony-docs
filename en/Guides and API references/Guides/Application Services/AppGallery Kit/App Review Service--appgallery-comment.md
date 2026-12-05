---
title: "App Review Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-comment
fileName: appgallery-comment
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit"
updated: "2026-12-02 11:48:24"
---
# App Review Service

With this service, users can submit reviews directly within the app, without navigating to the details page on AppGallery.

From version 6.0.0(20), the app review pop-up is supported.

#### Use Cases

You can use this API to launch an app review pop-up, allowing users to rate and comment on your app without navigating to the details page on AppGallery.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e1/v3/rUaz41W9QfShWH-SHcbtYQ/en-us_image_0000002828550201.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=B983C1EDC2F4D0C6FCD42AE1528FC3DCB99FF8B583E5F219687E4CB1DBC194C1)

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/7AYpZSFHSLiQzAR-1OxRPw/en-us_image_0000002828670131.png?HW-CC-KV=V1&HW-CC-Date=20261205T130456Z&HW-CC-Expire=31536000000&HW-CC-Sign=7731079C83900AFA7DE5F61C17312BD2FCCE8E4CD1DE6E5DAB4E861B76CB5072)

1. The user wants to leave a review within the app.
2. The app calls the [showCommentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-commentmanager#commentmanagershowcommentdialog) API to launch an app review pop-up.
3. AppGallery Kit returns the API call result to the app.
4. The app displays the review pop-up to the user.

#### Constraints

The app review service does not support the Emulator. Use a real device for debugging.

#### API Description

The app review service provides the following APIs. For details, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-commentmanager).

| API | Description |
| --- | --- |
| [showCommentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-commentmanager#commentmanagershowcommentdialog)(context: common.UIExtensionContext \| common.UIAbilityContext): Promise<void> | Launches an app review pop-up for users to rate and comment on your app. |

#### Development Procedure

1. Import the **commentManager** module and related common modules.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import type { common, Want } from '@kit.AbilityKit';
  import { commentManager} from '@kit.AppGalleryKit';
  ```
2. Call [showCommentDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-commentmanager#commentmanagershowcommentdialog) to launch a review pop-up.
  ```
  try {
    const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
    commentManager.showCommentDialog(uiContext).then(()=>{
      hilog.info(0, 'TAG', 'succeeded in showing commentDialog.');
    }).catch((error: BusinessError<Object>) => {
      hilog.error(0, 'TAG', `showCommentDialog failed, Code: ${error.code}, message: ${error.message}`);
    });
  } catch (error) {
    hilog.error(0, 'TAG', `showCommentDialog failed, Code: ${error.code}, message: ${error.message}`);
  }
  ```

#### Launching the App Review Page Through a Deep Link

To open the AppGallery review page for an app, you can use a deep link. In this way, when the relevant API is called by an app or when users tap the link on a web page, the app review page will be launched on the details page, where users can rate and comment on the app.

Construct a deep link by concatenating **bundleName** and **action**. **bundleName** represents the package name of the app for which the review page needs to be launched, while **action** should be implicitly set to **write-review**, which indicates that the review page will be launched after the details page is displayed. The format is as follows:

```
// bundleName indicates the package name of the app for which the review page needs to be launched, and action should be implicitly set to write-review, indicating that the review page will be launched after the details page is displayed.
uri: 'store://appgallery.huawei.com/app/detail?id=' + bundleName + '&action=write-review',
```

Call the [startAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#startability-2) method in an app to launch the app review page on AppGallery.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import type { common, Want } from '@kit.AbilityKit';
// ...

// Launch a specified review page on AppGallery through a deep link.
function startAppGalleryDetailAbility(context: common.UIAbilityContext, bundleName: string): void {
  let want: Want = {
    // Implicitly set action to ohos.want.action.appdetail.
    action: 'ohos.want.action.appdetail',
    // bundleName indicates the package name of the app for which the review page needs to be launched, and action should be implicitly set to write-review, indicating that the review page will be launched after the details page is displayed.
    uri: 'store://appgallery.huawei.com/app/detail?id=' + bundleName + '&action=write-review',
  };
  context.startAbility(want).then(() => {
    hilog.info(0x0001, 'TAG', 'Succeeded in starting Ability successfully.')
  }).catch((error: BusinessError) => {
    hilog.error(0x0001, 'TAG', `Failed to startAbility. Code: ${error.code}, message is ${error.message}`);
  });
}

@Entry
@Component
struct Index {
  // ...

  build() {
    Row() {
      Column() {
        // ...
        Button('DeepLink')
          .fontSize(24)
          .fontWeight(FontWeight.Bold)
          .onClick(() => {
            const context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
            // Set the value of bundleName, for example, com.huawei.hmsapp.books.
            const bundleName = 'xxxx';
            startAppGalleryDetailAbility(context, bundleName);
          })
        // ...
      }
      .width('100%')
    }
    .height('100%')
  }
}
```

Use a deep link on a web page to launch the review page of an app on AppGallery.

```
<html lang="en">
  <head>
    <meta charset="UTF-8">
  </head>
  <body>
    <div>
      <button type="button" onclick="openDeepLink()">Use deep link to launch review page on AppGallery</button>
    </div>
  </body>
</html>
<script>
  function openDeepLink() {
    window.open('store://appgallery.huawei.com/app/detail?id=com.xxxx.xxxx&action=write-review')
  }
</script>
```

#### Launching the App Review Page Through an App Linking URL

To open the AppGallery review page for an app, you can use an App Linking URL. In this way, when the relevant API is called by an app or when users tap the link on a web page, the app review page will be launched on the details page, where users can rate and comment on the app.

Construct an App Linking URL by concatenating **bundleName** and **action**. **bundleName** represents the package name of the app for which the review page needs to be launched, while **action** should be implicitly set to **write-review**, which indicates that the review page will be launched after the details page is displayed. The format is as follows:

```
let link: string = 'https://xxx/app/detail?id=' + bundleName + '&action=write-review';
```

Call the [openLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext#openlink12) API in an app to launch the page specified by the App Linking URL.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import type { common, Want } from '@kit.AbilityKit';
// ...

@Entry
@Component
struct Index {
  // ...

  build() {
    // ...
        Button('start app linking', { type: ButtonType.Capsule, stateEffect: true })
          .width('87%')
          .height('5%')
          .margin({ bottom: '12vp' })
          .onClick(() => {
            let context: common.UIAbilityContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
            // Configure different app package names to launch review pages of different apps. For example, set bundleName to com.huawei.hmsapp.books.
            let bundleName: string = 'xxxx';
            let link: string = 'https://xxx/app/detail?id=' + bundleName + '&action=write-review';
            // Display the app review page of the specified package name on AppGallery using App Linking as the preferred mode.
            context.openLink(link, { appLinkingOnly: false })
              .then(() => {
                hilog.info(0x0001, 'TAG', 'openlink success.');
              })
              .catch((error: BusinessError) => {
                hilog.error(0x0001, 'TAG', `openlink failed. Code: ${error.code}, message is ${error.message}`);
              });
          })
        // ...
  }
}
```

Open an App Linking URL on a web page.

```
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>Redirection example</title>
  </head>
  <body>
    <a href='https://appgallery.huawei.com/app/detail?id=bundleName&action=write-review'>Launch review page on AppGallery through an App Linking URL</a>
  </body>
</html>
```
