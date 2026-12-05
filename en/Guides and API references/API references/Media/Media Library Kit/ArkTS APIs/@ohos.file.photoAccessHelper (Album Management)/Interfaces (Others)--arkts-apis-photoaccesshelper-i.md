---
title: "Interfaces (Others)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-i
fileName: arkts-apis-photoaccesshelper-i
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > ArkTS APIs > @ohos.file.photoAccessHelper (Album Management)"
updated: "2026-12-02 11:54:35"
---
# Interfaces (Others)

The initial APIs of this module are supported since API version 10. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### Modules to Import

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
```

#### MediaChangeRequest11+

Media change request, which is the parent class of the asset change request and album change request.

**MediaChangeRequest** takes effect only after [applyChanges](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#applychanges11) is called.

#### Attributes

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| comment23+ | string | Yes | No | Used to verify the **MediaChangeRequest** type. If a class (such as [MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetchangerequest) or [MediaAlbumChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaalbumchangerequest)) object can be accessed, it is an implementation class of **MediaChangeRequest**. |

#### CreateOptions

Defines the options for creating an image or video asset.

The title must meet the following requirements:

- It must not contain a file name extension.
- The string length of the file name ranges from 1 to 255 bytes.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | Yes | Title of the image or video. **Atomic service API**: This API can be used in atomic services since API version 11. |
| subtype12+ | [PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12) | No | Yes | Subtype of the image or video file. **Atomic service API**: This API can be used in atomic services since API version 12. |

#### FetchOptions

Defines the retrieval options.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fetchColumns | Array<string> | No | No | Names of the columns specified for query. If this parameter is left blank for photos, photos are fetched by **'uri'**, **'media_type'**, **'subtype'**, and **'display_name'** by default. An error will be thrown if [get](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoasset#get) is used to obtain other attributes. Example: **fetchColumns: ['uri', 'title']**. If this parameter is left blank for albums, albums are fetched by **'uri'** and **'album_name'** by default. **Atomic service API**: This API can be used in atomic services since API version 20. |
| predicates | [dataSharePredicates.DataSharePredicates](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-datasharepredicates#datasharepredicates) | No | No | Predicates that specify the fetch criteria. **Atomic service API**: This API can be used in atomic services since API version 20. |

#### RequestOptions11+

Represents request options.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| deliveryMode | [DeliveryMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#deliverymode11) | No | No | Delivery mode of the requested asset. The value can be **FAST_MODE**, **HIGH_QUALITY_MODE**, or **BALANCE_MODE**. |
| compatibleMode15+ | [CompatibleMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#compatiblemode15) | No | Yes | HDR video transcoding policy, which can be **FAST_ORIGINAL_FORMAT_MODE** (maintaining the original HDR format) or **COMPATIBLE_FORMAT_MODE** (converting HDR content to SDR format). The default value is **FAST_ORIGINAL_FORMAT_MODE**. |
| mediaAssetProgressHandler15+ | [MediaAssetProgressHandler](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-mediaassetprogresshandler) | No | Yes | Callback used to return the HDR-to-SDR conversion progress. Set this parameter when you need to monitor the HDR-to-SDR conversion progress. If this parameter is not set, the conversion progress cannot be obtained. |

#### ChangeData

Defines the return value of the listener callback.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [NotifyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifytype) | No | No | Notification type. |
| uris | Array<string> | No | No | All URI strings with the same [NotifyType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifytype), which can be the URI of **PhotoAsset** or **Album**. |
| extraUris | Array<string> | No | No | URIs of the changed files in the album. The value may be undefined. Check whether the value is undefined before using it. |

#### TextContextInfo12+

Represents the text information about the recommended images.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | string | No | Yes | If images related to the text content need to be recommended based on the text (supporting simplified Chinese within 250 characters), configure this parameter. The default value of text is an empty string. |

**Example**

```
import { photoAccessHelper } from '@kit.MediaLibraryKit';
import { BusinessError } from '@kit.BasicServicesKit';

async function example() {
  try {
    let textInfo: photoAccessHelper.TextContextInfo = {
      text: 'Pandas at Shanghai Wild Zoo'
    };
    let recommendOptions: photoAccessHelper.RecommendationOptions = {
      textContextInfo: textInfo
    };
    let options: photoAccessHelper.PhotoSelectOptions = {
      MIMEType: photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE,
      maxSelectNumber: 1,
      recommendationOptions: recommendOptions
    };
    let photoPicker = new photoAccessHelper.PhotoViewPicker();
    photoPicker.select(options).then((photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
      console.info('PhotoViewPicker.select successfully, photoSelectResult uri: ' + JSON.stringify(photoSelectResult));
    }).catch((err: BusinessError) => {
      console.error(`PhotoViewPicker.select failed with err: ${err.code}, ${err.message}`);
    });
  } catch (error) {
    let err: BusinessError = error as BusinessError;
    console.error(`PhotoViewPicker failed with err: ${err.code}, ${err.message}`);
  }
}
```

#### PhotoCreationConfig12+

Represents the configuration for saving a media asset (image or video) to the media library, including the file name.

**Atomic service API**: This API can be used in atomic services since API version 12.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | Yes | Title of the image or video. Generated by the system when not passed in. The parameter specifications are as follows: - Should not contain an extension. - Characters that are not allowed include: . \ / : * ? " ' ` < > \| { } [ ] - The file name consists of the title + extension, and the file name string length ranges from [1, 255] bytes. |
| fileNameExtension | string | No | No | File extension. Value principle: - The IMAGE type supports 'jpg', 'png', 'gif', and so on. - The VIDEO type supports 'mp4', 'mov', and so on. **Note:** The extension length affects the maximum available length of the title parameter. |
| photoType | [PhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#phototype) | No | No | File type created [PhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#phototype). When set to IMAGE, an image file is created; when set to VIDEO, a video file is created. |
| subtype | [PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12) | No | Yes | Image or video file subtype. The default value is **DEFAULT**. See [PhotoSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photosubtype12). |

#### CreationSetting23+

Configuration for saving an image or video to the media library, including the saved file name and file type.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| title | string | No | Yes | Title of the image or video. Generated by the system when not passed in. The parameter specifications are as follows: - It should not contain an extension. - Characters that are not allowed include: . \ / : * ? " ' ` < > \| { } [ ] - The file name consists of the title + extension, and the file name string length ranges from [1, 255] bytes. |
| fileNameExtension | string | No | No | File extension. Value principle: - The IMAGE type supports 'jpg', 'png', 'gif', and so on. - The VIDEO type supports 'mp4', 'mov', and so on. **Note:** The extension length affects the maximum available length of the title parameter. |
| photoType | [PhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#phototype) | No | No | File type created, [PhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#phototype). When set to IMAGE, an image file is created; when set to VIDEO, a video file is created. |

#### PhotoAssetChangeInfo20+

Describes the information about a media asset.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the media asset. |
| mediaType | [PhotoType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#phototype) | No | No | Type of the media asset (image or video). |
| albumUri | string | No | No | URI of the album that the media asset belongs to. |
| isFavorite | boolean | No | No | Whether the media asset is marked as a favorite. **true** if marked, and **false** otherwise. **Since**: 26.0.0 |

#### PhotoAssetChangeData20+

Describes the detailed change data of a media asset.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| assetBeforeChange | [PhotoAssetChangeInfo](#photoassetchangeinfo20) \| null | No | No | Data of the media asset before change. In the case of asset addition, **assetBeforeChange** is null. |
| assetAfterChange | [PhotoAssetChangeInfo](#photoassetchangeinfo20) \| null | No | No | Data of the media asset after change. In the case of asset deletion, **assetAfterChange** is null. |
| isContentChanged | boolean | No | No | Whether the content of the media asset is changed. **true** if changed, **false** otherwise. |
| isDeleted | boolean | No | No | Whether the media asset is deleted. **true** if deleted, **false** otherwise. |

#### PhotoAssetChangeInfos20+

Describes the notification information about the change of a media asset.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [NotifyChangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifychangetype20) | No | No | Type of the media asset change. |
| assetChangeDatas | [PhotoAssetChangeData](#photoassetchangedata20)[] \| null | No | No | Array of changed media assets. If all media assets need to be queried again, **assetChangeDatas** is null. |
| isForRecheck | boolean | No | No | Whether the application should query all media assets again. **true** if the application should query all assets again, **false** otherwise. **NOTE** In scenarios involving bulk asset operations or abnormal notifications, **isForRecheck** will be **true**. In this case, the application should query all assets again. |

#### AlbumChangeInfo20+

Describes the album information.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| albumType | [AlbumType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#albumtype) | No | No | Type of the album. |
| albumSubtype | [AlbumSubtype](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#albumsubtype) | No | No | Subtype of the album. |
| albumName | string | No | No | Album name. |
| albumUri | string | No | No | URI of the album. |
| imageCount | number | No | No | Number of images in the album. |
| videoCount | number | No | No | Number of videos in the album. |
| count | number | No | No | Total number of assets in the album, including images and videos. |
| coverUri | string | No | No | URI of the album cover asset. |

#### AlbumChangeData20+

Describes the detailed change data of an album.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| albumBeforeChange | [AlbumChangeInfo](#albumchangeinfo20) \| null | No | No | Data of the album before change. If an album is added, **albumBeforeChange** is null. |
| albumAfterChange | [AlbumChangeInfo](#albumchangeinfo20) \| null | No | No | Data of the album after change. In the case of album deletion, **albumAfterChange** is null. |

#### AlbumChangeInfos20+

Describes the notification information about the change of an album.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | [NotifyChangeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#notifychangetype20) | No | No | Type of the album change. |
| albumChangeDatas | [AlbumChangeData](#albumchangedata20)[] \| null | No | No | Array of changed albums. If all albums need to be queried again, **albumChangeDatas** is null. |
| isForRecheck | boolean | No | No | Whether the application should query all albums again. **true** if the application should query all albums again, **false** otherwise. **NOTE** In scenarios involving bulk album operations or abnormal notifications, **isForRecheck** will be **true**. In this case, the application should query all albums again. |

#### GridPinchMode23+

Represents the pinch mode of the grid in the picker. After configuration, the grid display density can be adjusted through pinch gestures, allowing users to quickly browse or view media asset thumbnails in detail in different scenarios.

**Model restriction**: This API can be used only in the stage model.

**Atomic service API**: This API can be used in atomic services since API version 23.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| gridPinchModeType | [GridPinchModeType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#gridpinchmodetype23) | No | Yes | Grid pinch mode type. Configure this parameter when pinch functionality needs to be supported. When not passed in, pinch functionality is not supported by default. |
| defaultGridLevel | [GridLevel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#gridlevel23) | No | Yes | Grid level after the picker is started. The default value is **STANDARD**. |

#### AssetCompatibleCapability24+

Defines the asset compatibility capability.

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| supportedHighResolution | boolean | No | No | Whether the app supports obtaining high-resolution media assets. The value **true** indicates that high-resolution media assets can be requested, and the value **false** indicates that only standard-resolution media assets can be requested. **Atomic service API**: This API can be used in atomic services since API version 24. |
| supportedMimeType | Array<string> | No | Yes | Supported MIME type. - **image/heic**: The app supports the HEIF format. - **image/jpeg**: The app supports only the JPEG format. **Since**: 26.0.0 **Atomic service API**: This API can be used in atomic services since API version 26.0.0. |

#### MediaLibraryAvailability

Defines the availability information of the media library.

**Since**: 26.0.0

**Model restriction**: This API can be used only in the stage model.

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| availabilityStatus | [AvailabilityStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#availabilitystatus) | No | No | Availability status of the media library. |
| unavailabilityReason | string | No | No | Reason why the media library is unavailable, for example, "Database corrupted". |
