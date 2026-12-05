---
title: "media_asset_change_request_capi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-change-request-capi-h
fileName: capi-media-asset-change-request-capi-h
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:05"
---
# media_asset_change_request_capi.h

#### Overview

The file declares the APIs related to media asset change requests. You can use the APIs to change media assets.

**Library**: libmedia_asset_manager.so

**File to include**: <multimedia/media_library/media_asset_change_request_capi.h>

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Since**: 12

**Related module**: [MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest* OH_MediaAssetChangeRequest_Create(OH_MediaAsset* mediaAsset)](#oh_mediaassetchangerequest_create) | Creates an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithUri(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ResourceType resourceType, char* fileUri)](#oh_mediaassetchangerequest_addresourcewithuri) | Adds a resource of the given URI. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithBuffer(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ResourceType resourceType, uint8_t* buffer, uint32_t length)](#oh_mediaassetchangerequest_addresourcewithbuffer) | Adds a resource using ArrayBuffer data. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_GetWriteCacheHandler(OH_MediaAssetChangeRequest* changeRequest, int32_t* fd)](#oh_mediaassetchangerequest_getwritecachehandler) | Obtains the handler used for writing a file to cache. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_SaveCameraPhoto(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ImageFileType imageFileType)](#oh_mediaassetchangerequest_savecameraphoto) | Saves the photo taken by the camera. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_DiscardCameraPhoto(OH_MediaAssetChangeRequest* changeRequest)](#oh_mediaassetchangerequest_discardcameraphoto) | Discards the photo taken by the camera. |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_Release(OH_MediaAssetChangeRequest* changeRequest)](#oh_mediaassetchangerequest_release) | Releases an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |

#### Function Description

#### OH_MediaAssetChangeRequest_Create()

```
OH_MediaAssetChangeRequest* OH_MediaAssetChangeRequest_Create(OH_MediaAsset* mediaAsset)
```

**Description**

Creates an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* mediaAsset | Pointer to an [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset) instance. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* | Pointer to an **OH_MediaAssetChangeRequest** instance, or a null pointer if the creation fails. |

#### OH_MediaAssetChangeRequest_AddResourceWithUri()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithUri(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ResourceType resourceType, char* fileUri)
```

**Description**

Adds a resource of the given URI.

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | Type of the resource to add, which is specified by [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype). |
| char* fileUri | Pointer to the URI of the file. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_NO_SUCH_FILE**: The file does not exist. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. |

#### OH_MediaAssetChangeRequest_AddResourceWithBuffer()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithBuffer(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ResourceType resourceType, uint8_t* buffer, uint32_t length)
```

**Description**

Adds a resource using ArrayBuffer data.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | Type of the resource to add. |
| uint8_t* buffer | Pointer to the data buffer. |
| uint32_t length | Length of the data buffer, in bytes. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. |

#### OH_MediaAssetChangeRequest_GetWriteCacheHandler()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_GetWriteCacheHandler(OH_MediaAssetChangeRequest* changeRequest,int32_t* fd)
```

**Description**

Obtains the handler used for writing a file to cache.

**Required permissions**: ohos.permission.WRITE_IMAGEVIDEO

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |
| int32_t* fd | Output parameter, which is used to obtain the write handle of a temporary file. You can use this handle to write data to the temporary file. After using the handle, close it in a timely manner to avoid resource leakage. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. |

#### OH_MediaAssetChangeRequest_SaveCameraPhoto()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_SaveCameraPhoto(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ImageFileType imageFileType)
```

**Description**

Saves the photo taken by the camera.

- In non-YUV shooting mode, the encoding format of the saved photo is the same as that of Camera_Format.
- In YUV shooting mode, this API encodes the YUV object and saves it in a specified format based on MediaLibrary_ImageFileType.
- When this API is used together with OH_MediaAssetChangeRequest_AddResourceWithUri or OH_MediaAssetChangeRequest_AddResourceWithBuffer, the encoding format of the saved photo resource must be the same as that of the resource added by OH_MediaAssetChangeRequest_AddResourceWithUri or OH_MediaAssetChangeRequest_AddResourceWithBuffer.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |
| [MediaLibrary_ImageFileType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_imagefiletype) imageFileType | Type of the image file of the photo. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. |

#### OH_MediaAssetChangeRequest_DiscardCameraPhoto()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_DiscardCameraPhoto(OH_MediaAssetChangeRequest* changeRequest)
```

**Description**

Discards the photo taken by the camera.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. |

#### OH_MediaAssetChangeRequest_Release()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_Release(OH_MediaAssetChangeRequest* changeRequest)
```

**Description**

Releases an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance.

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | Pointer to an [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest) instance. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. |
