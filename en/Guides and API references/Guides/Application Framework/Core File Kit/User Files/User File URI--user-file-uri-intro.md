---
title: "User File URI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-uri-intro
fileName: user-file-uri-intro
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit > User Files"
updated: "2026-12-02 11:49:56"
---
# User File URI

As a unique identifier of a user file, the uniform resource identifier (URI) is usually used to specify the user file to be accessed or modified. Avoid using part of a URI for service code development.

#### URI Types

URIs can be classified into the following types:

- Document URI: Returned when you select or save a file through the file manager opened by picker. For details about the acquisition method, see [Obtaining a Document URI](#obtaining-a-document-uri).
- Media file URI: URI of an image or video selected from **Gallery** by picker; URI of an image or video obtained via the **photoAccessHelper** module; URI of an image, video, or audio file obtained via the **userFileManager** module. For details, see [Obtaining a Media File URI](#obtaining-a-media-file-uri).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/Fxxs0sZaQAGdyAsiQskI6g/en-us_image_0000002828549567.png?HW-CC-KV=V1&HW-CC-Date=20261205T130428Z&HW-CC-Expire=31536000000&HW-CC-Sign=8728F9DE5D6DE54C9298933118E3B6D4124E523701B05449BB67DA308A8826BD)

#### Document URI

#### Overview

The document URIs are in the following format:

'file://docs/storage/Users/currentUser/<relative_path>/test.txt'

The following table describes the fields in a document URI.

| URI Field | Description |
| --- | --- |
| 'file://docs/storage/Users/currentUser/' | Root directory of the file manager. |
| '<relative_path>/' | Relative path of the file, for example, **Download/** and **Documents/**. |
| 'test.txt' | Name of the file stored in the user file system. The supported file types vary depending on the file manager used. Common file types include TXT, JPG, MP4, and MP3. |

#### Obtaining a Document URI

1. Call [DocumentViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker#documentviewpicker) to select or save a file, which returns the URI of the selected or saved file.
2. Call [AudioViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker#audioviewpicker) to select or save an audio file, which returns the URI of the selected or saved file.

#### Using a Document URI

Apps can use this type of URI for further processing through [file management](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs). For sample code, see [Selecting Documents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/select-user-file#selecting-documents) and [Saving Documents](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/save-user-file#saving-documents) in the picker documentation.

#### Media File URI

#### Overview

The URI format varies depending on the media file type.

Image URI format:

- 'file://media/Photo/<id>/IMG_datetime_0001/displayName.jpg'

Video URI format:

- 'file://media/Photo/<id>/VID_datetime_0001/displayName.mp4'

Audio URI format:

- 'file://media/Audio/<id>/AUD_datetime_0001/displayName.mp3'

The following table describes the fields in a media file URI.

| URI Field | Description |
| --- | --- |
| 'file://media' | URI of a media file. |
| 'Photo' | URI of an image or video. |
| 'Audio' | URI of an audio file. |
| '<id>' | ID of the file after being processed in multiple tables in the database. It is not the value in the **file_id** column in the table. Do not use this ID to query files in the database. |
| 'IMG_datetime_0001' | Name of the image stored in the user file system without the file name extension. |
| 'VID_datetime_0001' | Name of the video stored in the user file system without the file name extension. |
| 'AUD_datetime_0001' | Name of the audio file stored in the user file system without the file name extension. |

#### Obtaining a Media File URI

1. Use [PhotoViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker) of PhotoAccessHelper to select image and video resources, which returns the URIs of the selected images and videos.
2. Call [getAssets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getassets) or [createAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#createasset) in the [photoAccessHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper) module to obtain the URI of the corresponding media file.
3. Use [AudioViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-picker#audioviewpicker) of Picker to select and save audio file resources, which returns the URI of the selected or saved audio file.

#### Using a Media File URI

Apps of the normal level can use this type of URI for further processing through the [photoAccessHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper) module. For sample code, see [Obtaining an Image or Video by URI](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker#obtaining-an-image-or-video-by-uri) in the media resource usage guide. This API requires the read permission for the album management module ([ohos.permission.READ_IMAGEVIDEO](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview#available-capabilities)). Pay attention to whether the app has this permission during use.

If a normal-level app does not want to request permissions, it can use the URI obtained through [PhotoViewPicker](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoviewpicker) of PhotoAccessHelper via temporary authorization, and call the [photoAccessHelper.getAssets](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#getassets) API to obtain the PhotoAsset object corresponding to the URI. The PhotoAsset object obtained in this way allows you to call the [getThumbnail](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoasset#getthumbnail) method to obtain the thumbnail, and use the [get](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoasset#get) API to read some information from [PhotoKeys](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photokeys).

The following information can be obtained from **PhotoKeys** through temporary authorization:

| Name | Value | Description |
| --- | --- | --- |
| URI | 'uri' | URI of the file. |
| PHOTO_TYPE | 'media_type' | Type of the media file. |
| DISPLAY_NAME | 'display_name' | File name displayed. |
| SIZE | 'size' | Size of the file. |
| DATE_ADDED | 'date_added' | Unix timestamp when the file was added, in seconds. |
| DATE_MODIFIED | 'date_modified' | Unix timestamp when the file content (not the file name) was last modified, in seconds. |
| DURATION | 'duration' | Duration, in milliseconds. |
| WIDTH | 'width' | Image width, in pixels. |
| HEIGHT | 'height' | Image height, in pixels. |
| DATE_TAKEN | 'date_taken' | Unix timestamp when the photo was taken, in seconds. |
| ORIENTATION | 'orientation' | Orientation of the image file. |
| TITLE | 'title' | Title in the file. |

The following example shows how to obtain the thumbnail and file information based on the media file URI with temporary authorization.

```
import { BusinessError } from '@kit.BasicServicesKit';
// ...
import { common } from '@kit.AbilityKit';
// ...
import { dataSharePredicates } from '@kit.ArkData';
// ...
import { photoAccessHelper } from '@kit.MediaLibraryKit';

// Define a URI array to receive the URIs returned by PhotoViewPicker.select.
let uris: string[] = [];

// ...

// Call PhotoViewPicker.select to select an image.
async function photoPickerGetUri() {
  try {
    let photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
    photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE;
    // Set the maximum number of images that can be selected to 1.
    photoSelectOptions.maxSelectNumber = 1;
    let photoPicker = new photoAccessHelper.PhotoViewPicker();
    // Wait for the user to select an image.
    let photoSelectResult: photoAccessHelper.PhotoSelectResult = await photoPicker.select(photoSelectOptions);
    console.info('PhotoViewPicker.select successfully, PhotoSelectResult uri: ' + JSON.stringify(photoSelectResult));
    uris = photoSelectResult.photoUris;
  } catch (err) {
    let error: BusinessError = err as BusinessError;
    console.error(`PhotoViewPicker failed with err, code is ${error.code}, message is ${error.message}`);
  }
}

// Obtain the context within the component.
async function uriGetAssets(context: common.UIAbilityContext): Promise<string> {
  // Check whether the uris array is empty.
  if (uris.length === 0) {
    throw new Error('No URIs available');
  }
  try {
    let phAccessHelper = photoAccessHelper.getPhotoAccessHelper(context);
    let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
    // Configure search criteria to query the image based on the URI returned by PhotoViewPicker.select.
    predicates.equalTo('uri', uris[0]);
    let fetchOption: photoAccessHelper.FetchOptions = {
      fetchColumns: [photoAccessHelper.PhotoKeys.WIDTH, photoAccessHelper.PhotoKeys.HEIGHT,
        photoAccessHelper.PhotoKeys.TITLE, photoAccessHelper.PhotoKeys.DURATION],
      predicates: predicates
    };
    let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> =
      await phAccessHelper.getAssets(fetchOption);
    // Obtain the PhotoAsset object corresponding to the URI. The file information is obtained from the PhotoAsset object.
    const asset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    console.info('asset displayName: ', asset.displayName);
    console.info('asset uri: ', asset.uri);
    console.info('asset photoType: ', asset.photoType);
    console.info('asset width: ', asset.get(photoAccessHelper.PhotoKeys.WIDTH));
    console.info('asset height: ', asset.get(photoAccessHelper.PhotoKeys.HEIGHT));
    console.info('asset title: ' + asset.get(photoAccessHelper.PhotoKeys.TITLE));
    // Obtain the thumbnail.
    asset.getThumbnail((err, pixelMap) => {
      if (err == undefined) {
        console.info('getThumbnail successful ' + JSON.stringify(pixelMap));
      } else {
        console.error('getThumbnail fail', err);
      }
    });
    // ...
  } catch (error) {
    console.error(`uriGetAssets failed with err, code is ${error.code}, message is ${error.message}`);
    return 'ReadMediaUriFail';
  }
  return 'ReadMediaUriFail';
}
```
