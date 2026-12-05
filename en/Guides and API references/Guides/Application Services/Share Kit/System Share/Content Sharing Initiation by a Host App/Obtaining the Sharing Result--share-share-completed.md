---
title: "Obtaining the Sharing Result"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-share-completed
fileName: share-share-completed
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Content Sharing Initiation by a Host App"
updated: "2026-12-02 11:49:37"
---
# Obtaining the Sharing Result

#### Use Cases

Starting from version 5.1.0(18), host apps can obtain sharing results.

You can collect statistics on the channels to which users share content based on your service requirements. The sharing channel information falls into either of the following types:

- A system operation name, which has a fixed value. For details, please refer to [ShareAbilityName](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-system-share#shareabilityname).
- A non-system operation name, which is in [bundleName]#[moduleName]#[abilityName] format.

#### Development Procedure

1. Import required modules.
  ```
  import { common } from '@kit.AbilityKit';
  import { systemShare } from '@kit.ShareKit';
  import { uniformTypeDescriptor as utd } from '@kit.ArkData';
  ```
2. Construct the data to be shared.
  ```
  // Construct ShareData. You need to configure a valid data record.
  let data: systemShare.SharedData = new systemShare.SharedData({
    utd: utd.UniformDataType.PLAIN_TEXT,
    content: 'Hello HarmonyOS'
  });
  ```
3. Register a sharing result event listener and start the sharing panel.
  ```
  // Build ShareController.
  let controller: systemShare.ShareController = new systemShare.ShareController(data);
  // Obtain the UIAbility context object.
  let uiContext: UIContext = this.getUIContext();
  let context: common.UIAbilityContext = uiContext.getHostContext() as common.UIAbilityContext;
  // Register a sharing result event listener.
  controller.on('shareCompleted', (result: systemShare.ShareOperationResult) => {
    console.info('shareCompleted name:', result.targetAbilityInfo.name);
    // Collect statistics based on the sharing channel.
  });
  
  // Display the sharing panel.
  controller.show(context, {
    previewMode: systemShare.SharePreviewMode.DEFAULT,
    selectionMode: systemShare.SelectionMode.SINGLE
  });
  ```
