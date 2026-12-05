---
title: "How do I obtain the application version number, version name, and screen resolution?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-71
fileName: faqs-ability-71
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:46:58"
---
# How do I obtain the application version number, version name, and screen resolution?

1. You can obtain the bundle information, including the application version number and version name, through the bundleManager module in @kit.AbilityKit.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  import { bundleManager } from '@kit.AbilityKit';
  
  // ...
  bundleManager.getBundleInfoForSelf(bundleManager.BundleFlag.GET_BUNDLE_INFO_WITH_APPLICATION).then((bundleInfo) => {
    let versionName = bundleInfo.versionName; //App version name
    let versionNo = bundleInfo.versionCode; //App version code
  }).catch((error: BusinessError) => {
    console.error('get bundleInfo failed, error is ' + error);
  })
  ```
2. Obtain screenDensity, which contains the screen resolution information, from context.config.
  ```
  import { common } from '@kit.AbilityKit';
  
  // ...
  // In the utility class: Save the context to AppStorage in the EntryAbility - onCreate lifecycle, then use AppStorage to retrieve it in the utility class
  let context = AppStorage.get('context') as common.UIAbilityContext;
  
  let screenDensity = context.config.screenDensity;
  ```
