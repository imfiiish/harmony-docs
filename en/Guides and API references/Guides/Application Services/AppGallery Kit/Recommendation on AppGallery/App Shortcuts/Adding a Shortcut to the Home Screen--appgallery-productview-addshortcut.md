---
title: "Adding a Shortcut to the Home Screen"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-addshortcut
fileName: appgallery-productview-addshortcut
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > Recommendation on AppGallery > App Shortcuts"
updated: "2026-12-02 11:49:24"
---
# Adding a Shortcut to the Home Screen

#### Use Cases

App shortcuts provide users with a convenient way to quickly access app functions and content. You can create a home screen shortcut using static resources or custom resources, and display a confirmation pop-up to the user. After the user confirms the operation, the shortcut will be added to the home screen. Shortcuts created using static resources are suitable for common, frequently used features, such as creating a new playlist, while shortcuts created using custom resources are intended for specific or temporary content, such as adding the latest news article.

A maximum of two shortcuts can be added for an app.

#### Service Process

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4d/v3/kqteK81wTHOVMdcZpRMiKg/en-us_image_0000002828670115.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=761F186468AF725D392CA4A3ACE5FF5420F43E0D112A1ECC145BEC95D514E12A)

1. The app calls the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API to check whether a shortcut can be added to the home screen.
2. AppGallery Kit obtains the shortcut information passed by the app and generates the check result.
3. AppGallery Kit returns the check result and validity period to the app.
4. After the check is passed, the app displays the entry for adding the shortcut to the user.
5. The user taps a button to add the shortcut.
6. The app calls the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API to request shortcut creation.
7. AppGallery Kit loads shortcut information and displays a confirmation pop-up.
8. The user confirms whether to add the shortcut to the home screen.
9. After the user confirms the addition of the shortcut to the home screen, AppGallery Kit processes the request.
10. AppGallery Kit returns the shortcut adding result to the app.

#### Constraints

- The Recommendation on AppGallery feature does not support the Emulator. Use a real device for debugging. If you use this service in the Emulator, the message "Unable to load content. Tap the screen to retry." will be displayed.
- The Recommendation on AppGallery feature supports phones, tablets, and PCs/2-in-1 devices. Starting from version 6.0.2(22), it is also supported on TVs.

#### API Description

For details about these APIs, please refer to the [API reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager).

| API | Description |
| --- | --- |
| [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), shortcutId: string, want: [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want), labelResName: string, iconResName: string): Promise<[CheckShortcutResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#checkshortcutresult)> | Verifies the home screen shortcut using static resources. |
| [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted-1)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), shortcutId: string, want: [Want](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-want), label: string, foregroundIcon: string, backgroundIcon: string): Promise<[CheckShortcutResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#checkshortcutresult)> | Verifies the home screen shortcut using custom resources. |
| [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut)(context: [common.UIAbilityContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-uiabilitycontext), tid: string): Promise<void> | Creates a home screen shortcut. |

#### Development Procedure

#### Creating a Home Screen Shortcut Using Static Resources

1. Import the **productViewManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common, Want } from '@kit.AbilityKit';
  ```
2. Construct parameters for calling the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API to verify the home screen shortcut.
  ```
  const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Corresponds to shortcutId configured in the shortcuts tag, for example, 'shortcutId': 'id_test1'.
  const shortcutId = 'id_test1';
  // Corresponds to the label resource index name configured in the shortcuts tag, for example, 'label': '$string:shortcut'.
  const labelResName = 'shortcut';
  // Corresponds to the icon resource index name configured in the shortcuts tag, for example, 'icon': '$media:aa_icon'.
  const iconResName = 'aa_icon';
  // Corresponds to want configured in the shortcuts tag.
  const want: Want = {
      bundleName: 'com.example.appgallery.kit.demo',
      moduleName: 'entry',
      abilityName: 'EntryAbility',
      parameters: {
          testKey: 'testValue'
      }
  };
  ```
  You need to [create a shortcut using static resources](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typical-scenario-configuration) in advance. The values of **shortcutId**, **labelResName**, **iconResName**, and **want** must be the same as those in the [shortcuts](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#shortcuts) tag. The **want** parameter supports only the **bundleName**, **moduleName**, **abilityName**, and **parameters** fields, and they must be the same as those configured in [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants).
  If a verification parameter changes, a new **tid** will be generated each time. Otherwise, the previous **tid** and the remaining time before expiration (specified by **expired**) will be returned.
3. Call the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API by passing parameters constructed in step 2 in sequence, and save the asynchronously returned result [CheckShortcutResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#checkshortcutresult).
  ```
  try {
      // ...
      productViewManager.checkPinShortcutPermitted(uiContext, shortcutId, want, labelResName,
          iconResName)
          .then((checkShortcutResult: productViewManager.CheckShortcutResult) => {
              hilog.info(0x0001, TAG,
                  `checkPinShortcutPermitted success result is ${JSON.stringify(checkShortcutResult)}`);
              this.tid = checkShortcutResult.tid ?? '';
              // ...
          }).catch((error: BusinessError) => {
          hilog.error(0x0001, TAG,
              `checkPinShortcutPermitted error. code is ${error.code}, message is ${error.message}`);
          // ...
      })
  } catch (err) {
      hilog.error(0x0001, TAG, `checkPinShortcutPermitted error: ${JSON.stringify(err)}`);
  }
  ```
4. Construct parameters for calling the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API to create a home screen shortcut.
  ```
  // Obtain the context of the current page.
  const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Attribute tid returned by the checkPinShortcutPermitted API.
  const tid = this.tid;
  ```
5. Pass the **uiContext** and **tid** parameters constructed in step 4 to the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API.
  ```
  try {
      // ...
      productViewManager.requestNewPinShortcut(uiContext, tid)
          .then(() => {
              hilog.info(0x0001, TAG, `requestNewPinShortcut success.`);
              // ...
          }).catch((error: BusinessError) => {
              hilog.error(0x0001, TAG,
                  `requestNewPinShortcut error. code is ${error.code}, message is ${error.message}`);
              // ...
  
      })
  } catch (err) {
      hilog.error(0x0001, TAG, `requestNewPinShortcut error: ${JSON.stringify(err)}`);
  }
  ```
  After the shortcut is successfully added to the home screen, the original verification result, represented by **tid**, will become invalid. If you add the shortcut to the home screen again, a new **tid** needs to be generated through verification.
  It is recommended that you call the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API in advance to ensure that the user has the permission to create a shortcut on the home screen, thereby avoiding invalid operations. After the user taps the button to add the shortcut to the home screen, call the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API to execute the request.
  To reduce the permission check time and improve the operation smoothness, you are advised not to call these two APIs consecutively after a user taps the add button.

#### Creating a Home Screen Shortcut Using Custom Resources

1. Import the **productViewManager** module and related common modules.
  ```
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { common, Want } from '@kit.AbilityKit';
  ```
2. Construct parameters for calling the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API to verify the home screen shortcut.
  ```
  const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Shortcut ID.
  const shortcutId = `${Date.now()}`;
  // bundleName, moduleName, and abilityName of the target app to be launched after the shortcut is tapped.
  const want: Want = {
      bundleName: 'com.example.appgallery.kit.demo',
      moduleName: 'entry',
      abilityName: 'EntryAbility',
      parameters: {
          testKey: 'testValue'
      }
  }
  // Text content displayed on the home screen.
  const label = 'shortcut';
  // App sandbox address for the icon of the shortcut displayed on the home screen. The icon must be in PNG or WebP format and should not exceed 100 KB.
  const foregroundIcon = uiContext.filesDir + '/icon.png';
  const backgroundIcon = '';
  ```
  The **want** parameter supports only the **bundleName**, **moduleName**, **abilityName**, and **parameters** fields, and they must be the same as those configured in [wants](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file#wants).
  Background-layer icons are not supported at the moment, so the **backgroundIcon** parameter must be set to an empty string.
  If a verification parameter changes, a new **tid** will be generated each time. Otherwise, the previous **tid** and the remaining time before expiration (specified by **expired**) will be returned.
3. Call the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted-1) API by passing parameters constructed in step 2 in sequence, and save the asynchronously returned result [CheckShortcutResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#checkshortcutresult).
  ```
  try {
      // ...
      productViewManager.checkPinShortcutPermitted(uiContext, shortcutId, want, label, foregroundIcon,
          backgroundIcon)
          .then(result => {
              hilog.info(0x0001, TAG,
                  `checkPinShortcutPermitted success result is ${JSON.stringify(result)}`);
              this.tid = result.tid ?? '';
              // ...
          }).catch((error: BusinessError) => {
              hilog.error(0x0001, TAG,
                  `checkPinShortcutPermitted error. code is ${error.code}, message is ${error.message}`);
              // ...
      })
  } catch (err) {
      hilog.error(0x0001, TAG, `checkPinShortcutPermitted error: ${JSON.stringify(err)}`);
  }
  ```
4. Construct parameters for calling the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API to create a home screen shortcut.
  ```
  // Obtain the context of the current page.
  const uiContext = this.getUIContext().getHostContext() as common.UIAbilityContext;
  // Attribute tid returned by the checkPinShortcutPermitted API.
  const tid = this.tid;
  ```
5. Call the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API by passing the parameters constructed in step 4.
  ```
  try {
      // ...
      productViewManager.requestNewPinShortcut(uiContext, tid)
          .then(() => {
              hilog.info(0x0001, TAG, `requestNewPinShortcut success.`);
              // ...
          }).catch((error: BusinessError) => {
              hilog.error(0x0001, TAG,
                  `requestNewPinShortcut error. code is ${error.code}, message is ${error.message}`);
              // ...
  
      })
  } catch (err) {
      hilog.error(0x0001, TAG, `requestNewPinShortcut error: ${JSON.stringify(err)}`);
  }
  ```
  After the shortcut is successfully added to the home screen, the original verification result, represented by **tid**, will become invalid. If you add the shortcut to the home screen again, a new **tid** needs to be generated through verification.
  To improve user experience, it is recommended that you call the [checkPinShortcutPermitted](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagercheckpinshortcutpermitted) API in advance. After the user taps the button to add the shortcut to the home screen, call the [requestNewPinShortcut](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerrequestnewpinshortcut) API to execute the request.
  You are advised not to call these two APIs consecutively after a user taps the add button.
