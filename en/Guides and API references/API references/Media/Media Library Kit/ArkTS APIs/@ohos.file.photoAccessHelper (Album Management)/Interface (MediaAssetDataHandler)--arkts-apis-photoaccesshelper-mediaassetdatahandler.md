---
title: "Interface (MediaAssetDataHandler)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetdatahandler
fileName: arkts-apis-photoaccesshelper-mediaassetdatahandler
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > ArkTS APIs > @ohos.file.photoAccessHelper (Album Management)"
updated: "2026-12-02 11:54:27"
---
# Interface (MediaAssetDataHandler)

Provides a media asset handler used to customize the media asset processing logic in **onDataPrepared**.

- The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The initial APIs of this interface are supported since API version 11.

#### Modules to Import

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
```

#### onDataPrepared11+

onDataPrepared(data: T, map?: Map<string, string>): void

Called when the requested media asset is ready. If an error occurs, **data** returned by the callback is **undefined**. Each media asset request corresponds to a callback.

Information returned by **map**:

| Map Key | Description |
| --- | --- |
| 'quality' | Image quality. The value **high** means high quality, and **low** means poor quality. |

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| data | T | Yes | Data of the image/video asset that is ready. If an error occurs, the parameter returned by the callback is **undefined**. The following data types are supported: ArrayBuffer, [ImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-imagesource), [MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-movingphoto), and boolean. When the parameter type is boolean, the value **true** indicates success and **false** indicates failure. |
| map12+ | Map<string, string> | No | Additional information about the image asset, such as the image quality. Currently, only **quality** is supported. |

**Example**

```
import { image } from '@kit.ImageKit';

class MediaHandler implements photoAccessHelper.MediaAssetDataHandler<image.ImageSource> {
  onDataPrepared = (data: image.ImageSource, map: Map<string, string>) => {
    if (data === undefined) {
      console.error('Error occurred when preparing data');
      return;
    }
    // Customize the processing logic for ImageSource.
    console.info('on image data prepared, photo quality is ' + map.get('quality'));
  }
}

class MediaDataHandler implements photoAccessHelper.MediaAssetDataHandler<ArrayBuffer> {
  onDataPrepared = (data: ArrayBuffer, map: Map<string, string>) => {
    if (data === undefined) {
      console.error('Error occurred when preparing data');
      return;
    }
    // Customize the processing logic for ArrayBuffer.
    console.info('on image data prepared, photo quality is ' + map.get('quality'));
  }
}

class MovingPhotoHandler implements photoAccessHelper.MediaAssetDataHandler<photoAccessHelper.MovingPhoto> {
  onDataPrepared = (data: photoAccessHelper.MovingPhoto, map: Map<string, string>) => {
    if (data === undefined) {
      console.error('Error occurred when preparing data');
      return;
    }
    // Customize the processing logic for MovingPhoto.
    console.info('on image data prepared, photo quality is ' + map.get('quality'));
  }
}
```
