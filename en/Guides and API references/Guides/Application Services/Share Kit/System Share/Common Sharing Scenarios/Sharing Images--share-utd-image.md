---
title: "Sharing Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-utd-image
fileName: share-utd-image
lang: en
section: "Guides and API references > Guides > Application Services > Share Kit > System Share > Common Sharing Scenarios"
updated: "2026-12-02 11:49:32"
---
# Sharing Images

Image sharing allows users to share one or more images to the target device or app.

- When receiving the images, the target device will save them to Gallery.
- When receiving the images, the target app can conveniently process the images. For example, a user can share an image with a MeeTime friend.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/y6KSCc1oTLmY1zJVbsQlJw/en-us_image_0000002800270592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130506Z&HW-CC-Expire=31536000000&HW-CC-Sign=0CE9E535A706DFB621C7E1827C3D13F3CF9339C230C24B5B67C84CA82F4F62F1)

#### Development Procedure

1. Import required modules.
  ```
  import { systemShare } from '@kit.ShareKit';
  import { uniformTypeDescriptor as utd } from '@kit.ArkData';
  import { common } from '@kit.AbilityKit';
  import { fileUri } from '@kit.CoreFileKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Construct the data to be shared.
  ```
  // Construct ShareData. You need to configure a valid data record.
  let uiContext: UIContext = this.getUIContext();
  let contextFaker: Context = uiContext.getHostContext() as Context;
  let filePath = contextFaker.filesDir + '/exampleImage.jpg'; // This is only an example. Replace it with the actual file path.
  // Obtain the precise UTD type.
  let utdTypeId = utd.getUniformDataTypeByFilenameExtension('.jpg', utd.UniformDataType.IMAGE);
  let shareData: systemShare.SharedData = new systemShare.SharedData({
    utd: utdTypeId,
    uri: fileUri.getUriFromPath(filePath),
    title: 'Image title', // If this parameter is not passed, the image file name will be displayed.
    description: 'Image description', // If this parameter is not passed, the image size will be displayed.
    // thumbnail: new Uint8Array() // You are advised to pass a suitable thumbnail for preview. If no thumbnail is passed, the original image will be used as the preview image by default.
  });
  ```
  You can use the [fileUri.getUriFromPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri#fileurigeturifrompath) method to obtain the file URI from the sandbox path.
3. Add a record.
  ```
  shareData.addRecord({
    utd: utdTypeId,
    uri: fileUri.getUriFromPath(filePath),
    title: 'Image title', // If this parameter is not passed, the image file name will be displayed.
    description: 'Image description' // If this parameter is not passed, the image size will be displayed.
  });
  ```
4. Start the sharing panel.
  ```
  // Display the sharing panel.
  let controller: systemShare.ShareController = new systemShare.ShareController(shareData);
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
  For details about the complete sample code, please refer to [Sample Code - Sharing Images](https://gitcode.com/harmonyos_samples/share-kit_-sample-code_-clientdemo_-arkts/blob/master/entry/src/main/ets/scenario/ImageScenario.ets).
