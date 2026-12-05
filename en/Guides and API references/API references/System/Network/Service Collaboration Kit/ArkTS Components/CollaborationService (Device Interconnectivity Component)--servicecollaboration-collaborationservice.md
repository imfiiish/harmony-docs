---
title: "CollaborationService (Device Interconnectivity Component)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicecollaboration-collaborationservice
fileName: servicecollaboration-collaborationservice
lang: en
section: "Guides and API references > API references > System > Network > Service Collaboration Kit > ArkTS Components"
updated: "2026-12-02 12:01:07"
---
# CollaborationService (Device Interconnectivity Component)

This module provides the [createCollaborationServiceMenuItems](#createcollaborationservicemenuitems) and [CollaborationServiceFilter](#collaborationservicefilter) components, which need to be used together to implement distributed cross-device capabilities, for example, calling the camera of a phone from a PC/2-in-1 device.

The [createCollaborationServiceMenuItems](#createcollaborationservicemenuitems) component is used to obtain a list of devices with required capabilities on the network. Users can then select a device to start the corresponding app. The [CollaborationServiceStateDialog](#collaborationservicestatedialog) component is used to display a dialog box to show the status of the app on the remote device.

**Since:** 5.0.0(12)

#### Modules to Import

```
import { CollaborationServiceStateDialog, createCollaborationServiceMenuItems, CollaborationServiceFilter} from '@kit.ServiceCollaborationKit';
```

#### createCollaborationServiceMenuItems

createCollaborationServiceMenuItems(businessFilter?: Array<CollaborationServiceFilter>): void

Device list selector, which needs to be called in the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component. It displays a list of devices with required capabilities on the network.

This method is a custom build function. Before using it, you need to understand [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Builder

**System capability:** SystemCapability.Collaboration.Service

**Device behavior differences:** This API is supported on PCs/2-in-1 devices and tablets. On other device types, the device list cannot be displayed, and the device interconnectivity capability is unavailable.

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| businessFilter | Array<[CollaborationServiceFilter](#collaborationservicefilter)> | No | Input capability type. The default value is **ALL**, which matches the cross-device photographing, document scanning, and gallery selector. For API 6.0.0(20) and later versions, the cross-device photographing, document scanning, gallery selector, video selector, and image and video selector are supported. For versions earlier than API 6.0.0(20), only the cross-device photographing, document scanning, and gallery selector are supported. |

**Example**

```
@Builder
myTestMenu() {
  Menu() {
    createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL]);
  }
}
```

#### createCollaborationServiceMenuItems

createCollaborationServiceMenuItems(businessFilter: Array<CollaborationServiceFilter>, canReceiveNumber: number): void

Device list selector, which needs to be called in the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component. It displays a list of devices with required capabilities on the network. This API can be used to customize the number of images that can be selected in the gallery of the remote device and passed to the local device.

This method is a custom build function. Before using it, you need to understand [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Builder

**System capability:** SystemCapability.Collaboration.Service

**Device behavior differences:** This API is supported on PCs/2-in-1 devices and tablets. On other device types, the device list cannot be displayed, and the device interconnectivity capability is unavailable.

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| businessFilter | Array<[CollaborationServiceFilter](#collaborationservicefilter)> | Yes | Input capability type. The default value is **ALL**, which matches the cross-device photographing, document scanning, and gallery selector. For API 6.0.0(20) and later versions, the cross-device photographing, document scanning, gallery selector, video selector, and image and video selector are supported. For versions earlier than API 6.0.0(20), only the cross-device photographing, document scanning, and gallery selector are supported. |
| canReceiveNumber | number | Yes | Maximum number of photos that can be passed. The value ranges from 1 to 50. If the value is less than or equal to **0**, the capability of the called device will not be started. If the value is greater than **50**, the value **50** is used. |

**Example**

```
@Builder
myTestMenu() {
  Menu() {
    createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 30);
  }
}
```

#### createCollaborationServiceMenuItems

createCollaborationServiceMenuItems(businessFilter: Array<CollaborationServiceFilter>, canReceiveMaxCount: number, deviceTypeFilter: Array<CollaborationDeviceFilterType> ): void

Device list selector, which needs to be called in the [Menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-menu) component. It displays a list of devices with required capabilities on the network. This API can be used to customize the number of images that can be selected in the gallery of the remote device and passed to the local device, and to customize the device type (phone, tablet, or PC/2-in-1) that can be selected of the remote device.

Specific calling strategy: A PC or 2-in-1 device can call a tablet or mobile phone. A tablet can call a phone. Since API version 6.1.0 (23), a phone, tablet, PC, or 2-in-1 device can call a phone that supports photographing, scanning, and gallery selection, tablet that supports photographing, scanning, and gallery selection, and PC/2-in-1 device that supports gallery selection.

This method is a custom build function. Before using it, you need to understand [@Builder](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-builder).

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Builder

**System capability:** SystemCapability.Collaboration.Service

**Since:** 6.1.0(23)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| businessFilter | Array<[CollaborationServiceFilter](#collaborationservicefilter)> | Yes | Input capability type. The default value is **ALL**, which matches the cross-device photographing, document scanning, and gallery selector. For API 6.0.0(20) and later versions, the cross-device photographing, document scanning, gallery selector, video selector, and image and video selector are supported. For versions earlier than API 6.0.0(20), only the cross-device photographing, document scanning, and gallery selector are supported. |
| canReceiveMaxCount | number | Yes | Maximum number of photos that can be passed. The value ranges from 1 to 50. If the value is less than or equal to **0**, the capability of the called device will not be started. If the value is greater than **50**, the value **50** is used. |
| deviceTypeFilter | Array<[CollaborationDeviceFilterType](#collaborationdevicefiltertype)> | Yes | Type of the device to be called. If this parameter is empty or set to an invalid value, the device will not be called. |

**Example**

```
@Builder
myTestMenu() {
  Menu() {
    createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 30, [CollaborationDeviceFilterType.PHONE, CollaborationDeviceFilterType.TABLET]);
  }
}
```

#### CollaborationServiceFilter

Enumerates capability types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.Service

**Since:** 5.0.0(12)

| Name | Value | Description |
| --- | --- | --- |
| ALL | 0 | Matches cross-device photographing, document scanning, and gallery selector. |
| TAKE_PHOTO | 1 | Matches cross-device photographing. |
| SCAN_DOCUMENT | 2 | Matches document scanning. |
| IMAGE_PICKER | 3 | Matches the gallery selector. |
| VIDEO_PICKER | 5 | Matches the video selector. **Since:** 6.0.0(20) |
| IMAGE_VIDEO_PICKER | 6 | Matches the image and video selector. **Since:** 6.0.0(20) |

**Example**

```
@Builder
myTestMenu() {
  Menu() {
    createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 30);
  }
}
```

#### CollaborationDeviceFilterType

Enumerates device types.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.Service

**Since:** 6.1.0(23)

| Name | Value | Description |
| --- | --- | --- |
| PHONE | 1 | Phone |
| TABLET | 2 | Tablet |
| PC_2IN1 | 3 | PC/2-in-1 device |

**Example**

```
@Builder
myTestMenu() {
  Menu() {
    createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 30, [CollaborationDeviceFilterType.PHONE, CollaborationDeviceFilterType.TABLET]);
  }
}
```

#### CollaborationServiceStateDialog

Displays a dialog box to show the status of the matched app on the remote device.

You need to implement the [onState](#onstate) method and define this dialog box component on the page. The collaboration framework calls this method to complete the services.

This component is a custom component. Before using it, you need to understand [@Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-custom-components#component).

**Model restriction:** This API can be used only in the stage model.

**Decorator:** @Component

**System capability:** SystemCapability.Collaboration.Service

**Since:** 5.0.0(12)

#### onState

onState: (stateCode: number, bufferType: string, buffer: ArrayBuffer) => void

Callback function used to receive data. **stateCode** indicates the service completion status, **bufferType** indicates the type of the returned data, and **buffer** indicates the returned data content. You need to implement the **onState** method based on the status and data, as well as the service logic.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.Service

**Since:** 5.0.0(12)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| stateCode | number | Yes | Service completion status. For details, please refer to the status code table below. |
| bufferType | string | Yes | Type of the data returned. **general.image**: Image. **general.fileName**: File name. **general.video**: Video. This type is supported since 6.1.0(23). |
| buffer | ArrayBuffer | Yes | When **bufferType** is set to **general.image**, the corresponding data is returned if the operation is successful, and null is returned if the operation fails. When **bufferType** is set to **general.video**, the URI of the app sandbox video is returned if the operation is successful, and null is returned if the operation fails. |

**Result codes:**

For details about the error codes, please refer to [Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-servicecollaboration).

| Result Code | Error Message |
| --- | --- |
| 0 | Success. |
| 1001202001 | The peer end cancels the operation. |
| 1001202002 | An error occurred within the collaborative framework. |
| 1001202003 | The local end cancels the operation. |
| 1001202004 | The device interconnectivity has been established. |
| 1001202005 | All images have been successfully sent back. |
| 1001202006 | Multiple images are being sent back. |
| 1001202007 | The number of input custom images is less than or equal to 0. |
| 1001202015 | All videos have been successfully sent back. |
| 1001202016 | Multiple videos are being sent back. |
| 1001202017 | Out of memory, video send back failed. |

#### build

build(): void

Default constructor of the struct. You cannot directly call this method.

**Model restriction:** This API can be used only in the stage model.

**System capability:** SystemCapability.Collaboration.Service

**Since:** 5.0.0(12)

**Example 1:**

For versions earlier than 6.0.0(20), refer to the sample code below to call an app on the remote device to obtain an image.

For details about device interconnectivity, please refer to [About This Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/servicecollaboration-service-overview).

```
import {
  createCollaborationServiceMenuItems,
  CollaborationServiceStateDialog,
  CollaborationServiceFilter
} from '@kit.ServiceCollaborationKit';
import { image } from '@kit.ImageKit';
import { hilog } from '@kit.PerformanceAnalysisKit';

@Entry
@Component
struct Index {
  @State picture: PixelMap | undefined = undefined;

  @Builder
  myTestMenu() {
    Menu() {
      createCollaborationServiceMenuItems([CollaborationServiceFilter.ALL], 30);
    }
  }

  build() {
    Column({ space: 20 }) {
      CollaborationServiceStateDialog({
        onState: (stateCode: number, bufferType: string, buffer: ArrayBuffer): void => this.doInsertPicture(stateCode,
          bufferType, buffer)
      })
      Button ('Use remote device to take photos')
        .type(ButtonType.Normal)
        .borderRadius(10)
        .bindMenu(this.myTestMenu)

      if (this.picture) {
        Image(this.picture)
          .borderStyle(BorderStyle.Dotted)
          .borderWidth(1)
          .objectFit(ImageFit.Contain)
          .height('80%')
          .onComplete((event) => {
            if (event != undefined) {
              hilog.info(0, 'MEMOMOCK', 'onComplete ' + event.loadingStatus);
            }
          })
      }
    }
    .padding(20)
    .width('100%')
    .alignItems(HorizontalAlign.Center)
  }

  doInsertPicture(stateCode: number, bufferType: string, buffer: ArrayBuffer): void {
    if (stateCode != 0) {
      return;
    }
    if (bufferType == 'general.image') {
      let imageSource = image.createImageSource(buffer);
      imageSource.createPixelMap().then((pixelMap) => {
        this.picture = pixelMap;
      }).catch((error: Error) => {
        hilog.error(0, 'MEMOMOCK', 'Create pixel map failed: ' + error);
      }).finally(() => {
        imageSource.release();
      });
    }
  }
}
```

**Example 2:**

For 6.0.0(20) and later versions, refer to the sample code below to call an app on the remote device to obtain an image and a video.

For details about device interconnectivity, please refer to [About This Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/servicecollaboration-service-overview).

```
import {
  createCollaborationServiceMenuItems, CollaborationServiceStateDialog
} from '@kit.ServiceCollaborationKit';
import { image } from '@kit.ImageKit';
import { hilog } from '@kit.PerformanceAnalysisKit';
import { util } from '@kit.ArkTS';

class VideoItem {
  id: string;
  src: string;

  constructor(id: string, src: string) {
    this.id = id;
    this.src = src;
  }
}

@Entry
@Component
struct Index {
  @State picture: PixelMap | undefined = undefined;
  controller: RichEditorController = new RichEditorController();
  options: RichEditorOptions = { controller: this.controller };
  @State videoSrc: string = '';
  @State videoItems: VideoItem[] = [];
  refreshId: number = 0;

  @Builder
  myToolBarMenu() {
    Menu() {
      // create collaboration camera menuItems to show camera devices.
      createCollaborationServiceMenuItems([0, 5], 50);
    }
  }

  aboutToAppear(): void {
    hilog.info(0, 'MEMOMOCK', 'aboutToAppear ');
  }

  aboutToDisappear(): void {
    hilog.info(0, 'MEMOMOCK', 'aboutToDisappear ');
  }

  build() {
    Column({ space: 20 }) {
      CollaborationServiceStateDialog({
        onState: (stateCode: number, dataType?: string, buffer?: ArrayBuffer): void =>
        this.doInsertPicture(stateCode, dataType, buffer)
      })
      Button ('Use remote device to take photos')
        .type(ButtonType.Normal)
        .borderRadius(10)
        .bindMenu(this.myToolBarMenu)
      RichEditor(this.options)
        .onReady(() => {
          hilog.info(0x0000, 'MEMOMOCK', 'RichEditor');
        }
        )
      Column() {
        List() {
          ForEach(this.videoItems, (item: VideoItem) => {
            ListItem() {
              Video({
                src: item.src,
                controller: new VideoController()
              })
                .objectFit(ImageFit.Auto)
                .width('20%')
                .height('20%')
                .margin({ top: 10, right: 10 })
                .onError((err) => {
                  hilog.error(0, 'MEMOMOCK', `code is ${err.code}, message is ${err.message}`);
                })
            }
          }, (item: VideoItem) => {
            hilog.info(0, 'MEMOMOCK', 'item id ' + item.id);
            hilog.info(0, 'MEMOMOCK', 'item src' + item.src);
            return item.id;
          });
        }
      }.padding({ bottom: '120vp' })
    }
    .width('100%')
    .alignItems(HorizontalAlign.Center);
  }

  doInsertPicture(stateCode: number, dataType?: string, buffer?: ArrayBuffer): void {
    hilog.info(0, 'MEMOMOCK', 'doInsertPicture is ' + stateCode)
    if (dataType == 'general.video') {
      let decoder = util.TextDecoder.create('utf-8');
      let uriStr = decoder.decodeToString(new Uint8Array(buffer));
      hilog.info(0, 'MEMOMOCK', 'Received URI: ' + uriStr);
      const newId = String(++this.refreshId);
      this.videoItems.push(new VideoItem(newId, uriStr));
    } else if (dataType == 'general.image') {
      let imageSource = image.createImageSource(buffer);
      imageSource && imageSource.createPixelMap().then((pixelMap) => {
        this.picture = pixelMap;
        if (this.controller) {
          this.controller.addImageSpan(pixelMap,
            {
              imageStyle:
              {
                size: ['200px', '200px']
              }
            });
        }
      }).catch((error: Error) => {
        hilog.error(0, 'MEMOMOCK', 'Create pixel map failed: ' + error);
      }).finally(() => {
        imageSource.release();
      });
    }
  }
}
```
