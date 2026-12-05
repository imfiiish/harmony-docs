---
title: "Launching HUAWEI Health for Users to Agree to the Privacy Statement"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/health-privacy-authorization
fileName: health-privacy-authorization
lang: en
section: "Guides and API references > Guides > Application Services > Health Service Kit > App Development > Developing Phone/Tablet Apps"
updated: "2026-12-02 11:49:31"
---
# Launching HUAWEI Health for Users to Agree to the Privacy Statement

#### Use Cases

A user needs to agree to the privacy agreement before using Health Service Kit for the first time on their device, which must be done in the HUAWEI Health app. Your app must instruct the user to open HUAWEI Health and agree to the privacy statement.

If error code [1002703001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-healthservice#section1002703001-privacy-agreement-not-agreed-to) is returned after you call an API specified in the following sections, refer to this section to instruct the user to open HUAWEI Health and agree to the Health Service Kit privacy statement.

#### Development Procedure

1. Add the **querySchemes** field in the **module.json5** file and configure **huaweischeme** in the list. **huaweischeme** is the scheme for redirecting to the HUAWEI Health app home screen, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/LP8R6IwcRQqY2wdZgu5yEg/en-us_image_0000002800270322.png?HW-CC-KV=V1&HW-CC-Date=20261205T130459Z&HW-CC-Expire=31536000000&HW-CC-Sign=8652D3888AEB4B104C8867B4EE2F1C48A6F88A09402C0BBAD2EEF79259C1B700)
2. Import the required functional modules.
  ```
  import { bundleManager, common, Want } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  import { productViewManager } from '@kit.AppGalleryKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
3. Call [canOpenLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagercanopenlink12) to check whether the HUAWEI Health app has been installed.
  - If the app has been installed, call openLink to start HUAWEI Health.
  - If HUAWEI Health has not been installed, call the API in Recommendation on AppGallery to guide the user to download it.
  ```
  try {
   // Obtain the context from the component and ensure that the return value of this.getUIContext().getHostContext() is UIAbilityContext.
    let result = bundleManager.canOpenLink('huaweischeme://healthapp/home/main');
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    if (result) {
      // Launch the HUAWEI Health app home screen for the user to agree to the privacy statement.
      let link: string = 'huaweischeme://healthapp/home/main';
      await context.openLink(link)
    } else {
      // Launch AppGallery to guide the user to download HUAWEI Health and agree to the privacy statement.
      const wantParam: Want = {
        parameters: {
          bundleName: 'com.huawei.hmos.health'
        }
      };
      const callback: productViewManager.ProductViewCallback = {
        onError: (error: BusinessError) => {
          hilog.error(0x0001, 'TAG', `Failed to open AppGallery.Code: ${error.code}, message: ${error.message}`);
        }
      }
      productViewManager.loadProduct(context, wantParam, callback);
    }
  } catch (err) {
    hilog.error(0x0000, 'testTag', `Failed to agree user privacy.Code: ${err.code}, message: ${err.message}`);
  }
  ```
