---
title: "moving_photo_capi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-moving-photo-capi-h
fileName: capi-moving-photo-capi-h
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:13"
---
# moving_photo_capi.h

#### Overview

The file declares the APIs related to moving photos. You can use the APIs to obtain moving photo information.

**Library**: libmedia_asset_manager.so

**File to include**: <multimedia/media_library/moving_photo_capi.h>

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Since**: 13

**Related module**: [MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [MediaLibrary_ErrorCode OH_MovingPhoto_GetUri(OH_MovingPhoto* movingPhoto, const char** uri)](#oh_movingphoto_geturi) | Obtains the URI of a moving photo. |
| [MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithUris(OH_MovingPhoto* movingPhoto, char* imageUri, char* videoUri)](#oh_movingphoto_requestcontentwithuris) | Requests the image data and video data of a moving photo and writes them to the specified URIs, respectively. |
| [MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithUri(OH_MovingPhoto* movingPhoto, MediaLibrary_ResourceType resourceType, char* uri)](#oh_movingphoto_requestcontentwithuri) | Requests the moving photo content of the specified resource type and writes it to the specified URI. |
| [MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithBuffer(OH_MovingPhoto* movingPhoto, MediaLibrary_ResourceType resourceType, const uint8_t** buffer, uint32_t* size)](#oh_movingphoto_requestcontentwithbuffer) | Requests the moving photo content of the specified resource type and returns it in ArrayBuffer format. |
| [MediaLibrary_ErrorCode OH_MovingPhoto_Release(OH_MovingPhoto* movingPhoto)](#oh_movingphoto_release) | Releases an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |

#### Function Description

#### OH_MovingPhoto_GetUri()

```
MediaLibrary_ErrorCode OH_MovingPhoto_GetUri(OH_MovingPhoto* movingPhoto, const char** uri)
```

**Description**

Obtains the URI of a moving photo.

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |
| const char** uri | Pointer to the URI of the moving photo object. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MovingPhoto_RequestContentWithUris()

```
MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithUris(OH_MovingPhoto* movingPhoto, char* imageUri,char* videoUri)
```

**Description**

Requests the image data and video data of a moving photo and writes them to the specified URIs, respectively.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |
| char* imageUri | Pointer to the URI of the file, to which the image data is written. |
| char* videoUri | Pointer to the URI of the file, to which the video data is written. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MovingPhoto_RequestContentWithUri()

```
MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithUri(OH_MovingPhoto* movingPhoto,MediaLibrary_ResourceType resourceType, char* uri)
```

**Description**

Requests the moving photo content of the specified resource type and writes it to the specified URI.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | Resource type, which is specified by [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype). |
| char* uri | Pointer to the URI of the file, to which the data is written. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MovingPhoto_RequestContentWithBuffer()

```
MediaLibrary_ErrorCode OH_MovingPhoto_RequestContentWithBuffer(OH_MovingPhoto* movingPhoto,MediaLibrary_ResourceType resourceType, const uint8_t** buffer, uint32_t* size)
```

**Description**

Requests the moving photo content of the specified resource type and returns it in ArrayBuffer format.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | Resource type, which is specified by [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype). |
| const uint8_t** buffer | Pointer to the buffer for storing the target file data., which is used to receive the requested resource content data. |
| uint32_t* size | Output parameter, which returns the size of the buffer data, in bytes. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MovingPhoto_Release()

```
MediaLibrary_ErrorCode OH_MovingPhoto_Release(OH_MovingPhoto* movingPhoto)
```

**Description**

Releases an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance.

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto)* movingPhoto | Pointer to an [OH_MovingPhoto](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-movingphoto) instance. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. |
