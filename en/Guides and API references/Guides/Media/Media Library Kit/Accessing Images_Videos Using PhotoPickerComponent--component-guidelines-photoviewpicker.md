---
title: "Accessing Images/Videos Using PhotoPickerComponent"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-guidelines-photoviewpicker
fileName: component-guidelines-photoviewpicker
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:27"
---
# Accessing Images/Videos Using PhotoPickerComponent

**PhotoPickerComponent** is a UI component that allows an application to access the image/video selected by the user without the permission for reading images/videos.

The following figures show the UI effects.

| Grid page | Full image page |
| --- | --- |
| ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/f9RSYUwnThKlXok6Uz3aNg/en-us_image_0000002828549999.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A587EBAA7A9B69AF319E1D1B0DBB23B332BE11026074492F858DD21FF2ABDA7) | ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b6/v3/nJq1YCGhTcyAq8UrXO0oyw/en-us_image_0000002828669927.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130450Z&HW-CC-Expire=31536000000&HW-CC-Sign=5E231EADB28D0C94F9804A631DF8B056DEE229FB042E42A608DF6700EB00966D) |

#### How to Develop

1. Import the **PhotoPickerComponent** and related modules.
  ```
  import {
    PhotoPickerComponent,
    PickerController,
    PickerOptions,
    DataType,
    BaseItemInfo,
    ItemInfo,
    PhotoBrowserInfo,
    ItemType,
    ClickType,
    MaxCountType,
    PhotoBrowserRange,
    ReminderMode,
    photoAccessHelper
  } from '@kit.MediaLibraryKit';
  ```
2. Create a **PickerOptions** instance and a **PickerController** instance for a **Picker** component.
  In **PickerOptions**, you can set the grid style (such as the check box background color and text color), preview direction, and maximum number of photos/videos that can be selected. For details, see [PickerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#pickeroptions).
  Through the **PickerController** instance, the application can send data to the **Picker** component.
  ```
  // Set parameters during component initialization.
  pickerOptions: PickerOptions = new PickerOptions();
  
  // After the component is initialized, control its behavior.
  @State pickerController: PickerController = new PickerController();
  
  // URI array of the selected images in the grid image.
  @State selectUris: Array<string> = new Array<string>();
  
  // Currently selected image URI.
  @State currentUri: string = '';
  
  // Indicates whether to display the photo browser. The value false indicates that the photo browser is not displayed, and the value true indicates that the photo browser page is displayed.
  @State isBrowserShow: boolean = false;
  ```
3. Initialize **PickerOptions**.
  The following contains only the parameters used in the sample code. For details about the supported parameters and value ranges, see [PickerOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#pickeroptions).
  ```
  // Set the media file types that can be selected on the picker grid page. Here, the image and video types are set.
  this.pickerOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
  // Set the maximum number of resources that can be selected on the grid page. In this example, the maximum number is 5.
  this.pickerOptions.maxSelectNumber = 5;
  // Select the prompt mode when the number of records reaches the maximum. In this example, a pop-up window is displayed.
  this.pickerOptions.maxSelectedReminderMode = ReminderMode.TOAST;
  // Set whether to display the search box on the picker page. The value false indicates that the search box is not displayed.
  this.pickerOptions.isSearchSupported = true;
  // Set the first grid on the grid page to the photographing button. The value false indicates that the photographing button is not displayed.
  this.pickerOptions.isPhotoTakingSupported = true;
  ```
4. Implement the callback functions.
  Implement the following callbacks to respond to user operations on the UI.
  - Callbacks to be invoked when the photo browser is displayed or exits or is switched. For details about the information reported, see [PhotoBrowserInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#photobrowserinfo).
  - Callbacks to be invoked when images/videos are selected. The image/video URIs will be returned to the application.
    - All URIs returned by the callback are read-only. You can read file data based on the URIs in the result set. However, you cannot directly use the URI to open an image/video in the Picker callback. Instead, you need to define a global variable to save the URI. For details, see [Reading File Data by URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker#reading-file-data-by-uri) and [Obtaining an Image or Video by URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker#obtaining-an-image-or-video-by-uri).
    - To obtain metadata such as the file size, access time, modification time, file name, and file path, you can use [@ohos.file.fs (File Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs) and [@ohos.file.fileuri (File URI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri) APIs based on the URI.
  - Callbacks to be invoked when an image (thumbnail item) or camera item is clicked. If a thumbnail item is clicked, the callback returns [ItemInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#iteminfo).
  - If a camera item is clicked, the callback starts the system camera or application for subsequent processing. For details about how to start the camera, see [cameraPicker.pick](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-camerapicker#camerapickerpick).
  For details about the supported callback events and their parameters, see [PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#photopickercomponent).
  ```
  // Callback to be invoked when a resource is selected. The resource information and selection mode are returned.
  // The application determines whether to select resources or whether to start the system camera based on its own services.
  private onItemClicked(itemInfo: ItemInfo, clickType: ClickType): boolean {
    if (!itemInfo) {
      return false;
    }
    let type: ItemType | undefined = itemInfo.itemType;
    let uri: string | undefined = itemInfo.uri;
    if (type === ItemType.CAMERA) {
      // If the type of the first grid on the grid page is ItemType.CAMERA, the button is a camera button.
      // If true is returned, the system camera is started. If false is returned, the application can start the camera by itself.
      return true;
    } else {
      // If a resource is selected:
      if (clickType === ClickType.SELECTED) {
        // The application processes its services.
        if (uri) {
          this.selectUris.push(uri);
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
        // If true is returned, the grid is selected. Otherwise, the grid is not selected.
        return true;
      } else {
        // If the resource is deselected:
        // The application processes its services.
        if (uri) {
          this.selectUris = this.selectUris.filter((item: string) => {
            return item != uri;
          });
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
        // If true is returned, the grid is deselected. Otherwise, the grid is not deselected.
        return true;
      }
    }
  }
  
  // Callback to be invoked when the thumbnail is clicked to enter the photo browser from the grid.
  private onEnterPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isBrowserShow = true;
    return true;
  }
  
  // Callback to be invoked when the photo browser exits.
  private onExitPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isBrowserShow = false;
    return true;
  }
  
  // After the callback is called, pickerController APIs can be called to send data to the Picker. Before the callback is called, pickerController APIs do not take effect.
  private onPickerControllerReady(): void {
    let elements: number[] = [PhotoBrowserUIElement.BACK_BUTTON];
    this.pickerController.setPhotoBrowserUIElementVisibility(elements, false); // Hide the Back button on the photo browser page.
  }
  
  // Callback to be invoked when the photo browser is swiped left or right.
  private onPhotoBrowserChanged(browserItemInfo: BaseItemInfo): boolean {
    this.currentUri = browserItemInfo.uri ?? '';
    return true;
  }
  
  // Callback to be invoked when the selected image is deleted.
  private onSelectedItemsDeleted(baseItemInfos: Array<BaseItemInfo>): void {
  }
  
  // Callback to be invoked when the number of selected items exceeds the maximum.
  private onExceedMaxSelected(exceedMaxCountType: MaxCountType): void {
  }
  
  // Callback to be invoked when the current album is deleted.
  private onCurrentAlbumDeleted(): void {
  }
  ```
5. Create a [PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#photopickercomponent).
  ```
  PhotoPickerComponent({
    pickerOptions: this.pickerOptions,
    onItemClicked: (itemInfo: ItemInfo, clickType: ClickType): boolean => this.onItemClicked(itemInfo, clickType),
    onEnterPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onEnterPhotoBrowser(photoBrowserInfo),
    onExitPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onExitPhotoBrowser(photoBrowserInfo),
    onPickerControllerReady: (): void => this.onPickerControllerReady(),
    onPhotoBrowserChanged: (browserItemInfo: BaseItemInfo): boolean => this.onPhotoBrowserChanged(browserItemInfo),
    onSelectedItemsDeleted: (BaseItemInfo: Array<BaseItemInfo>) => this.onSelectedItemsDeleted(BaseItemInfo),
    onExceedMaxSelected: (exceedMaxCountType: MaxCountType) => this.onExceedMaxSelected(exceedMaxCountType),
    onCurrentAlbumDeleted: () => this.onCurrentAlbumDeleted(),
    pickerController: this.pickerController,
  })
  ```
6. Use PickerController APIs to send data to the Picker component to control the behavior of **PhotoPickerComponent**.
  There are multiple usages. For details, see [PickerController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-file-photopickercomponent#pickercontroller).

#### Complete Sample Code

```
import {
  PhotoPickerComponent,
  PickerController,
  PickerOptions,
  DataType,
  BaseItemInfo,
  ItemInfo,
  PhotoBrowserInfo,
  ItemType,
  ClickType,
  MaxCountType,
  PhotoBrowserRange,
  ReminderMode,
  photoAccessHelper
} from '@kit.MediaLibraryKit';

@Entry
@Component
struct PhotoPickerComponentDemo {
  // Set parameters during component initialization.
  pickerOptions: PickerOptions = new PickerOptions();

  // After the component is initialized, control its behavior.
  @State pickerController: PickerController = new PickerController();

  // URI array of the selected images in the grid image.
  @State selectUris: Array<string> = new Array<string>();

  // Currently selected image URI.
  @State currentUri: string = '';

  // Indicates whether to display the photo browser. The value false indicates that the photo browser is not displayed, and the value true indicates that the photo browser page is displayed.
  @State isBrowserShow: boolean = false;

  aboutToAppear() {
    // Set the media file types that can be selected on the picker grid page. Here, the image and video types are set.
    this.pickerOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_VIDEO_TYPE;
    // Set the maximum number of resources that can be selected on the grid page. In this example, the maximum number is 5.
    this.pickerOptions.maxSelectNumber = 5;
    // Select the prompt mode when the number of records reaches the maximum. In this example, a pop-up window is displayed.
    this.pickerOptions.maxSelectedReminderMode = ReminderMode.TOAST;
    // Set whether to display the search box on the picker page. The value false indicates that the search box is not displayed.
    this.pickerOptions.isSearchSupported = true;
    // Set the first grid on the grid page to the photographing button. The value false indicates that the photographing button is not displayed.
    this.pickerOptions.isPhotoTakingSupported = true;
  }

  // Callback to be invoked when a resource is selected. The resource information and selection mode are returned.
  // The application determines whether to select resources or whether to start the system camera based on its own services.
  private onItemClicked(itemInfo: ItemInfo, clickType: ClickType): boolean {
    if (!itemInfo) {
      return false;
    }
    let type: ItemType | undefined = itemInfo.itemType;
    let uri: string | undefined = itemInfo.uri;
    if (type === ItemType.CAMERA) {
      // If the type of the first grid on the grid page is ItemType.CAMERA, the button is a camera button.
      // If true is returned, the system camera is started. If false is returned, the application can start the camera by itself.
      return true;
    } else {
      // If a resource is selected:
      if (clickType === ClickType.SELECTED) {
        // The application processes its services.
        if (uri) {
          this.selectUris.push(uri);
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
        // If true is returned, the grid is selected. Otherwise, the grid is not selected.
        return true;
      } else {
        // If the resource is deselected:
        // The application processes its services.
        if (uri) {
          this.selectUris = this.selectUris.filter((item: string) => {
            return item != uri;
          });
          this.pickerOptions.preselectedUris = [...this.selectUris];
        }
        // If true is returned, the grid is deselected. Otherwise, the grid is not deselected.
        return true;
      }
    }
  }

  // Callback to be invoked when the thumbnail is clicked to enter the photo browser from the grid.
  private onEnterPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isBrowserShow = true;
    return true;
  }

  // Callback to be invoked when the photo browser exits.
  private onExitPhotoBrowser(photoBrowserInfo: PhotoBrowserInfo): boolean {
    this.isBrowserShow = false;
    return true;
  }

  // After the callback is called, pickerController APIs can be called to send data to the Picker. Before the callback is called, pickerController APIs do not take effect.
  private onPickerControllerReady(): void {
  }

  // Callback to be invoked when the photo browser is swiped left or right.
  private onPhotoBrowserChanged(browserItemInfo: BaseItemInfo): boolean {
    this.currentUri = browserItemInfo.uri ?? '';
    return true;
  }

  // Callback to be invoked when the selected image is deleted.
  private onSelectedItemsDeleted(baseItemInfos: Array<BaseItemInfo>): void {
  }

  // Callback to be invoked when the number of selected items exceeds the maximum.
  private onExceedMaxSelected(exceedMaxCountType: MaxCountType): void {
  }

  // Callback to be invoked when the current album is deleted.
  private onCurrentAlbumDeleted(): void {
  }

  build() {
    Flex({
      direction: FlexDirection.Column,
      alignItems: ItemAlign.Start
    }) {
      PhotoPickerComponent({
        pickerOptions: this.pickerOptions,
        onItemClicked: (itemInfo: ItemInfo, clickType: ClickType): boolean => this.onItemClicked(itemInfo, clickType),
        onEnterPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onEnterPhotoBrowser(photoBrowserInfo),
        onExitPhotoBrowser: (photoBrowserInfo: PhotoBrowserInfo): boolean => this.onExitPhotoBrowser(photoBrowserInfo),
        onPickerControllerReady: (): void => this.onPickerControllerReady(),
        onPhotoBrowserChanged: (browserItemInfo: BaseItemInfo): boolean => this.onPhotoBrowserChanged(browserItemInfo),
        onSelectedItemsDeleted: (BaseItemInfo: Array<BaseItemInfo>) => this.onSelectedItemsDeleted(BaseItemInfo),
        onExceedMaxSelected: (exceedMaxCountType: MaxCountType) => this.onExceedMaxSelected(exceedMaxCountType),
        onCurrentAlbumDeleted: () => this.onCurrentAlbumDeleted(),
        pickerController: this.pickerController,
      })

      // Simulate the selection bar at the bottom of the application.
      if (this.isBrowserShow) {
        // Thumbnail of the selected image.
        Row() {
          ForEach(this.selectUris, (uri: string) => {
            if (uri === this.currentUri) {
              Image(uri).height(50).width(50)
                .onClick(() => {
                })
                .borderWidth(1)
                .borderColor('red')
            } else {
              Image(uri).height(50).width(50).onClick(() => {
                this.pickerController.setData(DataType.SET_SELECTED_URIS, this.selectUris);
                // Click the thumbnail at the bottom to switch the photo to be browsed to the thumbnail clicked. In this example, the view range is set to all, including images and videos.
                this.pickerController.setPhotoBrowserItem(uri, PhotoBrowserRange.ALL);
              })
            }
          }, (uri: string) => JSON.stringify(uri))
        }.alignSelf(ItemAlign.Center).margin(this.selectUris.length ? 10 : 0)
      } else {
        // Access the photo browser and preview the selected image.
        Button('Preview').width('33%').alignSelf(ItemAlign.Start).height('5%').margin(10).onClick(() => {
          if (this.selectUris.length > 0) {
            // Switch the picker component to the photo browser mode to browse the image.
            this.pickerController.setPhotoBrowserItem(this.selectUris[0], PhotoBrowserRange.SELECTED_ONLY);
          }
        })
      }
    }
  }
}
```
