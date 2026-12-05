---
title: "media_asset_manager_capi.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-manager-capi-h
fileName: capi-media-asset-manager-capi-h
lang: en
section: "Guides and API references > API references > Media > Media Library Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:07"
---
# media_asset_manager_capi.h

#### Overview

The file declares the APIs of the media asset manager. You can use the functions to request media assets in the media library.

**Library**: libmedia_asset_manager.so

**File to include**: <multimedia/media_library/media_asset_manager_capi.h>

**System capability**: SystemCapability.FileManagement.PhotoAccessHelper.Core

**Since**: 12

**Related module**: [MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager)

#### Summary

#### Functions

| Name | Description |
| --- | --- |
| [OH_MediaAssetManager* OH_MediaAssetManager_Create(void)](#oh_mediaassetmanager_create) | Creates an **OH_MediaAssetManager** instance. |
| [MediaLibrary_RequestId OH_MediaAssetManager_RequestImageForPath(OH_MediaAssetManager* manager, const char* uri, MediaLibrary_RequestOptions requestOptions, const char* destPath, OH_MediaLibrary_OnDataPrepared callback)](#oh_mediaassetmanager_requestimageforpath) | Requests an image in the specified directory. |
| [MediaLibrary_RequestId OH_MediaAssetManager_RequestVideoForPath(OH_MediaAssetManager* manager, const char* uri, MediaLibrary_RequestOptions requestOptions, const char* destPath, OH_MediaLibrary_OnDataPrepared callback)](#oh_mediaassetmanager_requestvideoforpath) | Requests a video in the specified directory. |
| [bool OH_MediaAssetManager_CancelRequest(OH_MediaAssetManager* manager, const MediaLibrary_RequestId requestId)](#oh_mediaassetmanager_cancelrequest) | Cancels a request based on the request ID. |
| [MediaLibrary_ErrorCode OH_MediaAssetManager_RequestMovingPhoto(OH_MediaAssetManager* manager, OH_MediaAsset* mediaAsset, MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId, OH_MediaLibrary_OnMovingPhotoDataPrepared callback)](#oh_mediaassetmanager_requestmovingphoto) | Requests a moving photo based on different policies. |
| [MediaLibrary_ErrorCode OH_MediaAssetManager_RequestImage(OH_MediaAssetManager* manager, OH_MediaAsset* mediaAsset, MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId, OH_MediaLibrary_OnImageDataPrepared callback)](#oh_mediaassetmanager_requestimage) | Requests an image based on different policies. |
| [MediaLibrary_ErrorCode OH_MediaAssetManager_Release(OH_MediaAssetManager* manager)](#oh_mediaassetmanager_release) | Releases an [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) instance. |
| [MediaLibrary_ErrorCode OH_MediaAssetManager_QuickRequestImage(OH_MediaAssetManager* manager, OH_MediaAsset* mediaAsset, MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId, OH_MediaLibrary_OnQuickImageDataPrepared callback)](#oh_mediaassetmanager_quickrequestimage) | Requests an image based on different policies. |

#### Function Description

#### OH_MediaAssetManager_Create()

```
OH_MediaAssetManager* OH_MediaAssetManager_Create(void)
```

**Description**

Creates an **OH_MediaAssetManager** instance.

**Since**: 12

**Return value**

| Type | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* | Pointer to the **OH_MediaAssetManager** instance created. This pointer is used to request and manage media library resources. |

#### OH_MediaAssetManager_RequestImageForPath()

```
MediaLibrary_RequestId OH_MediaAssetManager_RequestImageForPath(OH_MediaAssetManager* manager, const char* uri,MediaLibrary_RequestOptions requestOptions, const char* destPath, OH_MediaLibrary_OnDataPrepared callback)
```

**Description**

Requests an image in the specified directory.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to an **OH_MediaAssetManager** instance. |
| const char* uri | Pointer to the URI of the requested image. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) requestOptions | Options related to the media asset quality and delivery mode. This parameter specifies the resource request policy, such as the cache policy and network loading policy. |
| const char* destPath | Pointer to the destination directory of the requested video. |
| [OH_MediaLibrary_OnDataPrepared](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#oh_medialibrary_ondataprepared) callback | Callback to be invoked when the requested video is ready. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) | Request ID, which is used to identify the image resource request and can be used to cancel the request. |

#### OH_MediaAssetManager_RequestVideoForPath()

```
MediaLibrary_RequestId OH_MediaAssetManager_RequestVideoForPath(OH_MediaAssetManager* manager, const char* uri,MediaLibrary_RequestOptions requestOptions, const char* destPath, OH_MediaLibrary_OnDataPrepared callback)
```

**Description**

Requests a video in the specified directory.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to an **OH_MediaAssetManager** instance. |
| const char* uri | Pointer to the URI of the requested video. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) requestOptions | Options related to the media asset quality and delivery mode. This parameter specifies the resource request policy, such as the cache policy and network loading policy. |
| const char* destPath | Pointer to the destination directory of the requested video. |
| [OH_MediaLibrary_OnDataPrepared](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#oh_medialibrary_ondataprepared) callback | Callback to be invoked when the requested video is ready. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) | Request ID, which is used to identify the video resource request and can be used to cancel the request. |

#### OH_MediaAssetManager_CancelRequest()

```
bool OH_MediaAssetManager_CancelRequest(OH_MediaAssetManager* manager, const MediaLibrary_RequestId requestId)
```

**Description**

Cancels a request based on the request ID.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to an **OH_MediaAssetManager** instance. |
| const [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid) requestId | ID of the request to be canceled. |

**Return value**

| Type | Description |
| --- | --- |
| bool | Operation result. The value **true** is returned if the request is successfully canceled, and **false** is returned otherwise. |

#### OH_MediaAssetManager_RequestMovingPhoto()

```
MediaLibrary_ErrorCode OH_MediaAssetManager_RequestMovingPhoto(OH_MediaAssetManager* manager,OH_MediaAsset* mediaAsset, MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId,OH_MediaLibrary_OnMovingPhotoDataPrepared callback)
```

**Description**

Requests a moving photo based on different policies.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to the [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) instance. |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* mediaAsset | Pointer to the [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset) instance to be requested. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) requestOptions | Options related to the media asset quality and delivery mode. The options are specified by [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions). |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid)* requestId | Output parameter, which indicates the request [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid). The ID can be used to cancel the request or track the request status. |
| [OH_MediaLibrary_OnMovingPhotoDataPrepared](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#oh_medialibrary_onmovingphotodataprepared) callback | Called when the requested moving photo is ready. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MediaAssetManager_RequestImage()

```
MediaLibrary_ErrorCode OH_MediaAssetManager_RequestImage(OH_MediaAssetManager* manager, OH_MediaAsset* mediaAsset,MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId,OH_MediaLibrary_OnImageDataPrepared callback)
```

**Description**

Requests an image based on different policies.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 12

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to the [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) instance. |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* mediaAsset | Pointer to the [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset) instance to be requested. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) requestOptions | Options related to the media asset quality and delivery mode. The options are specified by [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions). |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid)* requestId | Output parameter, which indicates the request [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid). The ID can be used to cancel the request or track the request status. |
| [OH_MediaLibrary_OnImageDataPrepared](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#oh_medialibrary_onimagedataprepared) callback | Called when the requested image is ready. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |

#### OH_MediaAssetManager_Release()

```
MediaLibrary_ErrorCode OH_MediaAssetManager_Release(OH_MediaAssetManager* manager)
```

**Description**

Releases an [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) instance.

**Since**: 13

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to an [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager) instance. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_PARAMETER_ERROR**: incorrect parameters. Possible causes: 1. A mandatory parameter is not specified. 2. A parameter type is incorrect. 3. Parameter verification fails. |

#### OH_MediaAssetManager_QuickRequestImage()

```
MediaLibrary_ErrorCode OH_MediaAssetManager_QuickRequestImage(OH_MediaAssetManager* manager, OH_MediaAsset* mediaAsset, MediaLibrary_RequestOptions requestOptions, MediaLibrary_RequestId* requestId, OH_MediaLibrary_OnQuickImageDataPrepared callback)
```

**Description**

Requests an image based on different policies.

**Required permissions**: ohos.permission.READ_IMAGEVIDEO

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_MediaAssetManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetmanager)* manager | Pointer to an **OH_MediaAssetManager** instance. |
| [OH_MediaAsset](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* mediaAsset | Pointer to the **OH_MediaAsset** instance to be requested. |
| [MediaLibrary_RequestOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestoptions) requestOptions | Configuration item of the image request policy mode. |
| [MediaLibrary_RequestId](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-mediaassetmanager-medialibrary-requestid)* requestId | Pointer to the **MediaLibrary_RequestId** instance of the request. This parameter is an output parameter. |
| [OH_MediaLibrary_OnQuickImageDataPrepared](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#oh_medialibrary_onquickimagedataprepared) callback | Called when the requested image resource data is ready. |

**Return value**

| Type | Description |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | **MEDIA_LIBRARY_OK**: operation success. **MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED**: unsupported operation. **MEDIA_LIBRARY_PERMISSION_DENIED**: no access permission. **MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR**: internal system error. |
