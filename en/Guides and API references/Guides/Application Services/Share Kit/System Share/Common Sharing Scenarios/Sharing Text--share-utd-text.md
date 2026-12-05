---
title: "Sharing Text"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-text
fileName: share-utd-text
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Common Sharing Scenarios"
updated: "2026-12-02 11:49:37"
---
# Sharing Text

Text sharing allows users to share a piece of text to the target device or app.

- When receiving the text, the target device will save the text in the file manager as a .txt file.
- When receiving the text, the target app can conveniently process the text. For example, when a piece of text is shared with Notes, a new note will be generated for the text.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/y-ojir5cSGK8bt96kGX-Vw/en-us_image_0000002828550549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=16348731B9DAD94337EF31ACF4DB541FE57CCB1DB75786A06A9EDB55A446D400)

#### Development Procedure

1. Import required modules.
  ```
  import { systemShare } from '@kit.ShareKit';
  import { uniformTypeDescriptor as utd } from '@kit.ArkData';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Construct the data to be shared.
  ```
  // Construct ShareData. You need to configure a valid data record.
  let shareData: systemShare.SharedData = new systemShare.SharedData({
    utd: utd.UniformDataType.TEXT,
    content: 'This is a piece of text.',
    title: 'Text content', // If this parameter is not passed, the value of content will be displayed.
    description: 'Text description',
    // thumbnail: new Uint8Array() // You are advised to pass a suitable thumbnail. If no thumbnail is passed, the default text icon will be displayed.
  });
  ```
3. Add a record.
  ```
  shareData.addRecord({
    utd: utd.UniformDataType.TEXT,
    content: 'This is a piece of text.',
    title: 'Text content', // If this parameter is not passed, the value of content will be displayed.
    description: 'Text description'
  });
  ```
4. Start the sharing panel.
  ```
  // Display the sharing panel.
  let controller: systemShare.ShareController = new systemShare.ShareController(shareData);
  let uiContext: UIContext = this.getUIContext();
  let context: common.UIAbilityContext = uiContext.getHostContext() as common.UIAbilityContext;
  controller.show(context, {
    selectionMode: systemShare.SelectionMode.SINGLE,
    previewMode: systemShare.SharePreviewMode.DETAIL
  }).then(() => {
    console.info('ShareController show success.');
  }).catch((error: BusinessError) => {
    console.error(`ShareController show error. code: ${error.code}, message: ${error.message}`);
  });
  ```
  For details about the complete sample code, please refer to [Sample Code - Sharing Text](https://gitcode.com/harmonyos_samples/share-kit_-sample-code_-clientdemo_-arkts/blob/master/entry/src/main/ets/scenario/TextScenario.ets).
