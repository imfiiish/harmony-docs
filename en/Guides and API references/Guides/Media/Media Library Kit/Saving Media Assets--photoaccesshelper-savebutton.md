---
title: "Saving Media Assets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton
fileName: photoaccesshelper-savebutton
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:26"
---
# Saving Media Assets

To save images, videos, or similar files to Gallery, it is not necessary for the application to request the ohos.permission.WRITE_IMAGEVIDEO permission. Instead, the application can use the [SaveButton](#creating-a-media-asset-using-savebutton) or [authorization pop-up](#saving-a-media-asset-using-an-authorization-pop-up) to save the media assets to Gallery.

Media Library Kit handles image and video management. If you need to read and save audio files, use [AudioViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker#audioviewpicker).

#### Obtaining Supported Resource Formats for Saving

The following describes how to obtain image resource formats that can be saved.

**How to Develop**

Call [phAccessHelper.getSupportedPhotoFormats](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getsupportedphotoformats18) to obtain the supported image formats that can be saved.

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { common } from '@kit.AbilityKit';

@Entry({ routeName : 'Scene1' })
@Component
export struct Scene1 {
  @State outputText: string = 'Supported formats:\n';

  build() {
    NavDestination() {
      Column({ space: 20 }) {
        // ...

        Button('example')
          .width('80%')
          .height(50)
          .fontSize(16)
          .onClick(async () => {
            let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
            let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
            this.outputText = await example(phAccessHelper);
          })

        // ...
      }
      .width('100%')
      .height('100%')
    }
    .title('Supported Formats')
  }
}

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper): Promise<string> {
  try {
    let outputText = 'Supported formats:\n';
    // The value 1 means the supported image formats, and 2 means the supported video formats.
    let imageFormat = await phAccessHelper.getSupportedPhotoFormats(photoAccessHelper.PhotoType.IMAGE);
    let result = '';
    for (let i = 0; i < imageFormat.length; i++) {
      result += imageFormat[i];
      if (i !== imageFormat.length - 1) {
        result += ', ';
      }
    }
    outputText += result;
    console.info('getSupportedPhotoFormats success, data is ' + outputText);
    return 'getSupportedPhotoFormats success, data is\n' + outputText;
  } catch (error) {
    console.error('getSupportedPhotoFormats failed, errCode is', error);
    return 'getSupportedPhotoFormats failed, errCode is\n' + JSON.stringify(error);
  }
}
```

#### Creating a Media Asset Using SaveButton

For details about the SaveButton, see [SaveButton](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-security-components-savebutton) in the API reference. Before saving the media assets, you can call [registerChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#registerchange) to register a listener for the default URI ([DEFAULT_PHOTO_URI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#defaultchangeuri)). After the media assets are saved successfully, complete the subsequent services based on the [NOTIFY_ADD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifytype) notification received.

The following walks you through on how to create an image using the **SaveButton** security component.

**How to Develop**

1. Set the attributes of the security component.
2. Create a button with the security component.
3. Call [registerChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#registerchange) to register a listener for the default URI ([DEFAULT_PHOTO_URI](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#defaultchangeuri)).
4. Use [MediaAssetChangeRequest.createImageAssetRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest#createimageassetrequest11) and [PhotoAccessHelper.applyChanges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#applychanges11) to create an image asset.
5. Call [getAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest#getasset11) to obtain the saved assets and asset URI. After receiving the [NOTIFY_ADD](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifytype) notification, complete the subsequent services.

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { common } from '@kit.AbilityKit';
import { dataSharePredicates } from '@kit.ArkData';
// ...
@Entry({ routeName : 'Scene2' })
@Component
export struct Scene2 {
  @State statusMessage: string = '';
  @State imageSource: string = '';
  uriString: string = '';

  saveButtonOptions: SaveButtonOptions = {
    icon: SaveIconStyle.FULL_FILLED,
    text: SaveDescription.SAVE_IMAGE,
    buttonType: ButtonType.Capsule
  }// Set properties of SaveButton.

 // ...

  onCallback = (changeData: photoAccessHelper.ChangeData) => {
    for (let i = 0; i < changeData.uris.length; i++) {
      // After the assets are saved to media library successfully, an asset URI of type NOTIFY_ADD will be detected by the listener.
      if (changeData.uris[i] === this.uriString && changeData.type === photoAccessHelper.NotifyType.NOTIFY_ADD) {
        let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
        predicates.equalTo(photoAccessHelper.PhotoKeys.URI, changeData.uris[i]);
        let fetchOptions: photoAccessHelper.FetchOptions = {
          fetchColumns: [],
          predicates: predicates
        };

        let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
        let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
        phAccessHelper.getAssets(fetchOptions, async (err, fetchResult) => {
          if (fetchResult !== undefined) {
            let photoAsset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
            if (photoAsset !== undefined) {
              console.info('getAssets successfully');
            }
          }
          phAccessHelper.unRegisterChange(photoAccessHelper.DefaultChangeUri.DEFAULT_PHOTO_URI);
        });
      }
    }
  }

  build() {
    NavDestination() {
      Column({ space: 20 }) {
        // ...

        SaveButton(this.saveButtonOptions) // Create a button with SaveButton.
          .onClick(async (event, result: SaveButtonOnClickResult) => {
            if (result == SaveButtonOnClickResult.SUCCESS) {
              try {
                let context: Context = this.getUIContext().getHostContext() as common.UIAbilityContext;
                let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
                
                // Register the default listener.
                phAccessHelper.registerChange(
                  photoAccessHelper.DefaultChangeUri.DEFAULT_PHOTO_URI, true, this.onCallback);

                // Ensure that the asset specified by fileUri exists.
                let fileUri = 'file://' + context.filesDir + '/test.jpg';
                let assetChangeRequest: photoAccessHelper.MediaAssetChangeRequest =
                  photoAccessHelper.MediaAssetChangeRequest.createImageAssetRequest(context, fileUri);

                await phAccessHelper.applyChanges(assetChangeRequest);

                this.uriString = assetChangeRequest.getAsset().uri;
                this.statusMessage = 'createAsset successfully, uri: ' + this.uriString;
                console.info('createAsset successfully, uri: ' + this.uriString);
              } catch (err) {
                this.statusMessage = `create asset failed with error: ${err.code}, ${err.message}`;
                console.error(`create asset failed with error: ${err.code}, ${err.message}`);
              }
            } else {
              this.statusMessage = 'SaveButtonOnClickResult create asset failed';
              console.error('SaveButtonOnClickResult create asset failed');
            }
          })

        // ...
      }
      .width('100%')
      .height('100%')
    }
    .title('SaveButton Example')
  }
}
```

In addition to specifying the asset in the application sandbox directory using **fileUri**, you can add the asset using ArrayBuffer. For details, see the [addResource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest#addresource11-1).

#### Saving a Media Asset Using an Authorization Pop-Up

The following walks you through on how to save an image using an authorization pop-up.

**How to Develop**

1. Specify the URI of the [application file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access) to be saved to the media library. (The file must be in the application sandbox.)
2. Set parameters such as the file name extension, image file type, title (optional) and image subtype (optional) of the image to save.
3. Call [showAssetsCreationDialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#showassetscreationdialog12) to obtain the target [media file URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro#media-file-uri) through an authorization pop-up.
  To display the application name in the dialog box, the API relies on the configuration of **label** and **icon** under **abilities** in the **module.json5** file. If they are not configured, no application name is displayed in the dialog box. If the passed URI is a sandbox path, images or videos can be saved but cannot be previewed.
4. Write the image content from the application sandbox to the file specified by the target URI in the media library.

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { common } from '@kit.AbilityKit';
import { fileIo } from '@kit.CoreFileKit';

// ...

async function example(
  phAccessHelper: photoAccessHelper.PhotoAccessHelper,
  context: common.UIAbilityContext
): Promise<string> {
  let desFile: fileIo.File | null = null;
  let srcFile: fileIo.File | null = null;
  try {
    // Specify the URI of the image to be saved to the application sandbox directory.
    let srcFileUri = context.filesDir + '/test.jpg';
    let srcFileUris: string[] = [
      srcFileUri
    ];
    // Set the parameters of the image to save: file extension, image type, title, and subtype (the latter two are optional).
    let photoCreationConfigs: photoAccessHelper.PhotoCreationConfig[] = [
      {
        title: 'test', // This parameter is optional.
        fileNameExtension: 'jpg',
        photoType: photoAccessHelper.PhotoType.IMAGE,
        subtype: photoAccessHelper.PhotoSubtype.DEFAULT,
      }
    ];

    console.info('Source URI: ' + srcFileUri);
    // Obtain the target URI in the media library through dialog-based authorization.
    let desFileUris: string[] =
      await phAccessHelper.showAssetsCreationDialog(srcFileUris, photoCreationConfigs);
    console.info('Destination URIs: ' + JSON.stringify(desFileUris));
    // Write the image from the sandbox directory to the file specified by the target URI in the media library.
    desFile = await fileIo.open(desFileUris[0], fileIo.OpenMode.WRITE_ONLY);
    srcFile = await fileIo.open(srcFileUri, fileIo.OpenMode.READ_ONLY);
    await fileIo.copyFile(srcFile.fd, desFile.fd);
    console.info('create asset by dialog successfully');
    return 'create asset by dialog successfully';
  } catch (err) {
    console.error(`failed to create asset by dialog successfully errCode is: ${err.code}, ${err.message}`);
    return `failed to create asset by dialog successfully errCode is: ${err.code}, ${err.message}`;
  } finally {
    if (srcFile) {
      fileIo.closeSync(srcFile);
    }
    if (desFile) {
      fileIo.closeSync(desFile);
    }
  }
}
```
