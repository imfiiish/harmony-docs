---
title: "Using PickerController to Replace Original Images with Edited Images"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/medialibrary-pickercontroller
fileName: medialibrary-pickercontroller
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:28"
---
# Using PickerController to Replace Original Images with Edited Images

#### Replacing Images/Videos Displayed in PhotoPicker

Applications can obtain the permission to read and edit images or videos selected by users from Picker. Once the edited images or videos are stored in the application sandbox, you can call an API to send the edited images or videos to PhotoPicker and specify the original images or videos to replace. Picker then replaces the original images or videos with the received ones.

The following figure shows the effect.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/Vg2BVsSKS_WA6mqgs6r5Cw/en-us_image_0000002828550001.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=02452795B0D47800F48B05E66F543166BA4BAA5AAED23C3BC4BD091184466BBF)

#### How to Develop

1. Import picker and file management modules.
  ```
  import { PickerController } from '@kit.MediaLibraryKit';
  import { fileUri } from '@kit.CoreFileKit';
  ```
2. Create a parameter list.
  ```
  @State pickerController: PickerController = new PickerController();
  @State originUrl: string = ''; // URI of the original image.
  @State replaceUrl: string = ''; // URI of the sandbox that stores the edited image.
  ```
3. Call [replacePhotoPickerPreview()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#replacephotopickerpreview15) to replace the image or video.
  ```
  this.pickerController.replacePhotoPickerPreview(this.originUrl, this.replaceUrl, (a, b) => {
    console.log("hello this.pickerController.replaceUrl code res:" + b)
  })
  ```

#### Saving Images/Videos Displayed on Picker to Gallery

The application should specify the images or videos to be saved, which should be within the scope of the replaced display. Once the application calls the API, PhotoPicker saves the images or videos displayed on Picker to Gallery. Ensure that the saved content is the same as the images or videos to be displayed.

The effect is demonstrated in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/2zIilwc2QyaQOBy52VqumQ/en-us_image_0000002828669929.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130451Z&HW-CC-Expire=31536000000&HW-CC-Sign=B4D5749CCC92B21A93CB5B2933AA9F99D58502D9AA1BF76FC74E8130C82D76CD)

#### How to Develop

1. Import picker and file management modules.
  ```
  import photoAccessHelper from '@ohos.file.photoAccessHelper';
  import { PickerController, PickerOptions, SaveMode } from '@kit.MediaLibraryKit';
  import { fileUri } from '@kit.CoreFileKit';
  ```
2. Create a parameter list.
  ```
  @State pickerController: PickerController = new PickerController();
  @State originUrl: string = ''; // URI of the original image.
  @State replaceUrl: string = ''; // URI of the sandbox that stores the edited image.
  ```
3. Call [saveTrustedPhotoAssets()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#savetrustedphotoassets15) to save the image or video to Gallery.
  ```
  this.pickerController.saveTrustedPhotoAssets(this.replaceUris, (a, b) => {
    console.log("hello this.pickerController.save as new code a.code:" + a.code + ",a.message:" + a.message + ",res:" + b)
  }, photoCreationConfigs, SaveMode.SAVE_AS); // SaveMode: SAVE_AS = 0, OVERWRITE = 1
  ```
  This API depends on [pickerController.replacePhotoPickerPreview](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#replacephotopickerpreview15). **pickerController.replacePhotoPickerPreview** must be executed before [pickerController.saveTrustedPhotoAssets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#savetrustedphotoassets15).

#### Complete Sample Code

```
import {
  SaveMode,
} from '@ohos.file.PhotoPickerComponent';
import {
  photoAccessHelper,
  AlbumPickerOptions,
  PhotoPickerComponent,
  PickerController,
  PickerOptions,
  ItemInfo,
  PhotoBrowserInfo,
  ItemType,
  ClickType,
  BaseItemInfo,
} from '@kit.MediaLibraryKit'

@Entry
@Component
struct Index {
  @State pickerController: PickerController = new PickerController();
  pickerOptions: PickerOptions = new PickerOptions();
  albumOptions: AlbumPickerOptions = new AlbumPickerOptions();
  // URI array of the selected image.
  @State selectedUris: Array<string> = new Array<string>();
  @State allBackGroundColor: number = 0xf1f3f5;
  // Whether to display in the photo browser.
  @State isInPhotoBrowser: boolean = false;
  @State originUrl: string = ''; // URI of the original image.
  @State EditedUris: Array<string> = new Array<string>(); // URI array after editing.

  private onEnterPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isInPhotoBrowser = true;
    return false;
  }

  private onExitPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isInPhotoBrowser = false;
    return false;
  }

  private onSelect(uri: string): void {
    // Save the URI of the image to be replaced.
    this.originUrl = uri;
  }

  private onItemClicked(itemInfo: ItemInfo, clickType: ClickType): boolean {
    if (!itemInfo) {
      return false;
    }
    let type: ItemType | undefined = itemInfo.itemType;
    let uri: string | undefined = itemInfo.uri;
    if (type === ItemType.CAMERA) {
      return true;
    } else if (type === ItemType.THUMBNAIL) {
      if (clickType === ClickType.SELECTED) {
        if (uri) {
          // Add the selected image to the selectedUris array to display the information about the selected image.
          this.selectedUris.push(uri);
        }
      } else {
        if (uri) {
          // Deselect the image and delete the element from selectedUris.
          this.selectedUris = this.selectedUris.filter((item: string) => {
            return item !== uri;
          })
        }
      }
    }
    return true;
  }

  private onSelectedItemsDeleted(baseItemInfos: Array<BaseItemInfo>): void {
    for (let info of baseItemInfos) {
      if (info?.uri) {
        // If an element is deleted, the element in selectedUris is deleted.
        this.selectedUris = this.selectedUris.filter((item: string) => {
          return info?.uri != item;
        })
      }
    }
  }

  aboutToAppear() {
    // Set the media file types that can be selected on the picker grid page. Here, the image and video types are set.
    this.pickerOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
  }

  build() {
    Row() {
      Stack() {
        Column() {
          Row() {
            Button('Save As').width('25%').height('50%').margin({ top: 10}).onClick(() => {
              console.log("----save as new:--------------------------------------------");
              let replaceUris: Array<string> = [];
              this.EditedUris.forEach((uri: string) => {
                replaceUris.push(uri);
              });
              // Save the URI array of the edited image to Gallery using saveTrustedPhotoAssets. If SaveMode is set to SAVE_AS, the image is saved as a file.
              this.pickerController.saveTrustedPhotoAssets(replaceUris, (a, b) => {
                console.log("this.pickerController.save as new, res:" + b);
              }, undefined, SaveMode.SAVE_AS);
            }).margin(10)

            Button ('Overwrite').width('25%').height('50%').margin({ top: 10}).onClick(() => {
              console.log("----save as overwrite:--------------------------------------------");
              let replaceUris: Array<string> = [];
              this.EditedUris.forEach((uri: string) => {
                replaceUris.push(uri);
              });
              // Save the URI array of the edited image to Gallery using saveTrustedPhotoAssets. If SaveMode is set to OVERWRITE, the image is overwritten.
              this.pickerController.saveTrustedPhotoAssets(replaceUris, (a, b) => {
                console.log("this.pickerController.save override, res:" + b)
              }, undefined, SaveMode.OVERWRITE);
            }).margin(10)

            Button('Replace Url').width('25%').height('50%').margin({ top: 10 }).onClick(() => {
              // Simulate the URI of the modified image.
              let newLocal = this.originUrl.split('.');
              let mediaType = newLocal[newLocal.length - 1];
              let editUri = newLocal[0] + "EDITED." + mediaType;
              // Put the URI of the edited image in the global editing array.
              this.EditedUris.push(editUri);
              // Replace the image selected by the user in the **PhotoPickerComponent** with the image edited by the application.
              this.pickerController.replacePhotoPickerPreview(this.originUrl, editUri, (a, b) => {
                console.log("this.pickerController.replaceUrl code" + JSON.stringify(a) + ", res:" + JSON.stringify(b))
              })
            }).margin(10)
          }.width('100%').height('10%')

          Row() {
            ForEach(this.selectedUris, (uri: string) => {
              Image(uri).height('95%').width('20%').backgroundColor(this.allBackGroundColor).onClick(() => {
              })
            }, (uri: string) => JSON.stringify(uri))
          }.width('100%').height('15%')

          PhotoPickerComponent({
            pickerOptions: this.pickerOptions,
            onSelect: (uri: string): void => this.onSelect(uri),
            onItemClicked: (itemInfo: ItemInfo, clickType: ClickType): boolean => this.onItemClicked(itemInfo,
              clickType),
            onEnterPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onEnterPhotoBrowser(photoBrowserInfo),
            onExitPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onExitPhotoBrowser(photoBrowserInfo),
            onSelectedItemsDeleted: (baseItemInfos: Array<BaseItemInfo>): void => this.onSelectedItemsDeleted(baseItemInfos),
            pickerController: this.pickerController,
          }).height('87%')
            .width('100%')
            .backgroundColor('#F1F3F5')
        }.width('100%').height('100%')
      }
    }
  }
}
```
