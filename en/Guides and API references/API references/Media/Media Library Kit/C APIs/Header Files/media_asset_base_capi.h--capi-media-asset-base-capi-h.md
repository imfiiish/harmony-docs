---
title: "media_asset_base_capi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h
fileName: capi-media-asset-base-capi-h
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:02"
---
# media_asset_base_capi.h

#### Overview

The file declares the structs and enums for the media asset manager.

**Library**: libmedia_asset_manager.so

**File to include**: <multimedia/media_library/media_asset_base_capi.h>

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Since**: 12

**Related module**: [MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) | MediaLibrary_RequestId | Describes a request ID. A value of this type is returned when a media asset is requested. The request ID can be used to cancel a request. |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) | OH_MediaAssetManager | Describes the media asset manager. You can use this struct to create a media asset manager instance. If the creation fails, nullptr is returned. |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) | OH_MediaAssetChangeRequest | Describes a media asset change request. This struct provides the capability of handling media asset change requests. |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) | OH_MovingPhoto | Describes a moving photo. This struct provides the capability of obtaining information about a moving photo. |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset) | OH_MediaAsset | Describes a media asset. This struct provides the capability of encapsulating media file attributes. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) | MediaLibrary_RequestOptions | Defines how media assets are requested and processed. This struct is used to define the request policy of a media asset. |

#### Enums

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [MediaLibrary_ErrorCode](#medialibrary_errorcode) | MediaLibrary_ErrorCode | Enumerates the error codes of the media library. |
| [MediaLibrary_DeliveryMode](#medialibrary_deliverymode) | MediaLibrary_DeliveryMode | Enumerates the delivery modes of the requested media asset. |
| [MediaLibrary_MediaType](#medialibrary_mediatype) | MediaLibrary_MediaType | Enumerates the media asset types. |
| [MediaLibrary_MediaSubType](#medialibrary_mediasubtype) | MediaLibrary_MediaSubType | Enumerates the media asset subtypes. |
| [MediaLibrary_ResourceType](#medialibrary_resourcetype) | MediaLibrary_ResourceType | Enumerates the media library resource types. |
| [MediaLibrary_ImageFileType](#medialibrary_imagefiletype) | MediaLibrary_ImageFileType | Enumerates the image file types. |
| [MediaLibrary_MediaQuality](#medialibrary_mediaquality) | MediaLibrary_MediaQuality | Enumerates the media resource quality, which varies with the specified delivery mode for the requested media asset. For details about the delivery modes, see [MediaLibrary_DeliveryMode](#medialibrary_deliverymode). |
| [MediaLibrary_MediaContentType](#medialibrary_mediacontenttype) | MediaLibrary_MediaContentType | Enumerates the media content types. |

#### Functions

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void (*OH_MediaLibrary_OnDataPrepared)(int32_t result, MediaLibrary_RequestId requestId)](#oh_medialibrary_ondataprepared) | OH_MediaLibrary_OnDataPrepared | Callback used to return the result of the media resource request. This callback is triggered when the requested media asset is ready. This callback is used to notify the app of the request result. The app can determine whether the request is successful based on the result and match the request based on the request ID. |
| [typedef void (*OH_MediaLibrary_OnImageDataPrepared)(MediaLibrary_ErrorCode result, MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type,OH_ImageSourceNative* imageSourceNative)](#oh_medialibrary_onimagedataprepared) | OH_MediaLibrary_OnImageDataPrepared | Callback used to return the result of the image source request. This callback is triggered when the requested image source is ready. This callback is used to return the image source object to the app. You can use **imageSourceNative** to perform subsequent operations such as image decoding. |
| [typedef void (*OH_MediaLibrary_OnMovingPhotoDataPrepared)(MediaLibrary_ErrorCode result, MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type, OH_MovingPhoto* movingPhoto)](#oh_medialibrary_onmovingphotodataprepared) | OH_MediaLibrary_OnMovingPhotoDataPrepared | Callback used to return the result of the moving photo request. This callback is triggered when the requested moving photo is ready. It is used to return the moving photo object to the app. You can obtain the image and video data contained in the moving photo using **movingPhoto**. |
| [typedef void (*OH_MediaLibrary_OnQuickImageDataPrepared)(MediaLibrary_ErrorCode result, MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type, OH_ImageSourceNative* imageSourceNative, OH_PictureNative* pictureNative)](#oh_medialibrary_onquickimagedataprepared) | OH_MediaLibrary_OnQuickImageDataPrepared | This callback is called when the requested image source is ready. If an image buffer exists in the system, an image object is returned, reducing the encoding time. |

#### Variables

| Name | Description |
| --- | --- |
| static const int32_t UUID_STR_MAX_LENGTH = 37 | Maximum length of a request ID. **Since**: 12 |

#### Enum Description

#### MediaLibrary_ErrorCode

```
enum MediaLibrary_ErrorCode
```

**Description**

Enumerates the error codes of the media library.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_OK = 0 | Operation success. |
| MEDIA_LIBRARY_PERMISSION_DENIED = 201 | No access permission. |
| MEDIA_LIBRARY_PARAMETER_ERROR = 401 | A mandatory parameter is not specified, the parameter type is incorrect, or parameter verification failed. |
| MEDIA_LIBRARY_NO_SUCH_FILE = 23800101 | The file does not exist. |
| MEDIA_LIBRARY_INVALID_DISPLAY_NAME = 23800102 | Invalid display name. |
| MEDIA_LIBRARY_INVALID_ASSET_URI = 23800103 | Invalid asset URI. |
| MEDIA_LIBRARY_INVALID_PHOTO_KEY = 23800104 | Invalid PhotoKey. |
| MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED = 23800201 | Unsupported operation. |
| MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR = 23800301 | Internal system error. Retry the operation and check logs. Possible causes: 1. The database is corrupted. 2. The file system is abnormal. 3. The IPC request timed out. |

#### MediaLibrary_DeliveryMode

```
enum MediaLibrary_DeliveryMode
```

**Description**

Enumerates the delivery modes of the requested media asset.

**MEDIA_LIBRARY_FAST_MODE**: Deliver the media asset available without considering its quality.

**MEDIA_LIBRARY_HIGH_QUALITY_MODE**: Deliver a media asset with high quality. If there is no high-quality asset available, trigger the process for creating a high-quality asset. Then, return the high-quality asset that is successfully created.

**MEDIA_LIBRARY_BALANCED_MODE**: Return the high-quality asset if there is any. Otherwise, return a low-quality asset first and trigger the process for creating a high-quality asset. Then, return the high-quality asset that is successfully created.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_FAST_MODE = 0 | Fast mode. |
| MEDIA_LIBRARY_HIGH_QUALITY_MODE = 1 | High-quality mode. |
| MEDIA_LIBRARY_BALANCED_MODE = 2 | Balance mode. |

#### MediaLibrary_MediaType

```
enum MediaLibrary_MediaType
```

**Description**

Enumerates the media asset types.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_IMAGE = 1 | Image. |
| MEDIA_LIBRARY_VIDEO = 2 | Video. |

#### MediaLibrary_MediaSubType

```
enum MediaLibrary_MediaSubType
```

**Description**

Enumerates the media asset subtypes.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_DEFAULT = 0 | Photo, which is the default type. |
| MEDIA_LIBRARY_MOVING_PHOTO = 3 | Moving photo. |
| MEDIA_LIBRARY_BURST = 4 | Burst photo. |

#### MediaLibrary_ResourceType

```
enum MediaLibrary_ResourceType
```

**Description**

Enumerates the media library resource types.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_IMAGE_RESOURCE = 1 | Image resource. |
| MEDIA_LIBRARY_VIDEO_RESOURCE = 2 | Video resource. |

#### MediaLibrary_ImageFileType

```
enum MediaLibrary_ImageFileType
```

**Description**

Enumerates the image file types.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_IMAGE_JPEG = 1 | JPEG. |
| MEDIA_LIBRARY_IMAGE_HEIF = 2 | HEIF. **Since**: 23 |
| MEDIA_LIBRARY_FILE_VIDEO = 3 | MPEG. **Since**: 19 |

#### MediaLibrary_MediaQuality

```
enum MediaLibrary_MediaQuality
```

**Description**

Enumerates the media resource quality,

which varies with the specified delivery mode for the requested media asset. For details about the delivery modes, see [MediaLibrary_DeliveryMode](#medialibrary_deliverymode).

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_QUALITY_FAST = 1 | Media asset available without considering its quality. |
| MEDIA_LIBRARY_QUALITY_FULL = 2 | High-quality media asset. |

#### MediaLibrary_MediaContentType

```
enum MediaLibrary_MediaContentType
```

**Description**

Enumerates the media content types.

**Since**: 12

| Enum | Description |
| --- | --- |
| MEDIA_LIBRARY_COMPRESSED = 1 | Common image formats, such as JPEG, HEIC, and GIF. |
| MEDIA_LIBRARY_PICTURE_OBJECT = 2 | Object that encapsulates the PixelMap, GainMap, and image metadata after decoding, making it convenient for applications to perform editing and display operations. For detailed operations on this object, see [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative). |

#### Function Description

#### OH_MediaLibrary_OnDataPrepared()

```
typedef void (*OH_MediaLibrary_OnDataPrepared)(int32_t result, MediaLibrary_RequestId requestId)
```

**Description**

Callback used to return the result of the media resource request. This callback is triggered when the requested media asset is ready. This callback is used to notify the app of the request result. The app can determine whether the request is successful based on the result and match the request based on the request ID.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| int32_t result | Request processing result. |
| MediaLibrary_RequestId requestId | Request ID. |

#### OH_MediaLibrary_OnImageDataPrepared()

```
typedef void (*OH_MediaLibrary_OnImageDataPrepared)(MediaLibrary_ErrorCode result,MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type,OH_ImageSourceNative* imageSourceNative)
```

**Description**

Callback used to return the result of the image source request. This callback is triggered when the requested image source is ready. This callback is used to return the image source object to the app. You can use **imageSourceNative** to perform subsequent operations such as image decoding.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](#medialibrary_errorcode) result | Request processing result, which is specified by [MediaLibrary_ErrorCode](#medialibrary_errorcode). |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) requestId | Request ID, which is specified by [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid). |
| [MediaLibrary_MediaQuality](#medialibrary_mediaquality) mediaQuality | Quality of the requested source, which is specified by [MediaLibrary_MediaQuality](#medialibrary_mediaquality). |
| [MediaLibrary_MediaContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediacontenttype) type | Media content type of the requested source, which is specified by [MediaLibrary_MediaContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediacontenttype). |
| [OH_ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagesourcenative)* imageSourceNative | Pointer to the [OH_ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagesourcenative) instance obtained when the requested image is ready. |

#### OH_MediaLibrary_OnMovingPhotoDataPrepared()

```
typedef void (*OH_MediaLibrary_OnMovingPhotoDataPrepared)(MediaLibrary_ErrorCode result,MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type,OH_MovingPhoto* movingPhoto)
```

**Description**

Callback used to return the result of the moving photo request. This callback is triggered when the requested moving photo is ready. It is used to return the moving photo object to the app. You can obtain the image and video data contained in the moving photo using **movingPhoto**.

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](#medialibrary_errorcode) result | Request processing result, which is specified by [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode). |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) requestId | Request ID, which is specified by [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid). |
| [MediaLibrary_MediaQuality](#medialibrary_mediaquality) mediaQuality | Quality of the requested resource, which is specified by [MediaLibrary_MediaQuality](#medialibrary_mediaquality). |
| [MediaLibrary_MediaContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediacontenttype) type | Media content type of the requested resource, which is specified by [MediaLibrary_MediaContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediacontenttype). |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to the [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance obtained when the requested moving photo is ready. |

#### OH_MediaLibrary_OnQuickImageDataPrepared()

```
typedef void (*OH_MediaLibrary_OnQuickImageDataPrepared)(MediaLibrary_ErrorCode result, MediaLibrary_RequestId requestId, MediaLibrary_MediaQuality mediaQuality, MediaLibrary_MediaContentType type, OH_ImageSourceNative* imageSourceNative, OH_PictureNative* pictureNative)
```

**Description**

Callback used to return the result of a quick image resource request. This callback is triggered when the requested image data is ready. If an image buffer exists in the system, an image object is returned through **pictureNative**, reducing the encoding time. Otherwise, an image source object is returned through **imageSourceNative**.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](#medialibrary_errorcode) result | Result of processing the requested resource. |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) requestId | **MediaLibrary_RequestId** of the requested resource. |
| [MediaLibrary_MediaQuality](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediaquality) mediaQuality | **MediaLibrary_MediaQuality** of the requested resource. |
| [MediaLibrary_MediaContentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_mediacontenttype) type | **MediaLibrary_MediaContentType** of the requested resource. |
| [OH_ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-imagesourcenative)* imageSourceNative | Used to obtain the **OH_ImageSourceNative** information when preparing the image file. Otherwise, **imageSourceNative** is null. |
| [OH_PictureNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-picturenative)* pictureNative | Used to obtain the **OH_PictureNative** information when preparing the image source. Otherwise, **pictureNative** is null. |
