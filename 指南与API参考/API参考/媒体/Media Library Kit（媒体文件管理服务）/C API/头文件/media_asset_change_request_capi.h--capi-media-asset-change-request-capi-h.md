---
title: "media_asset_change_request_capi.h"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-change-request-capi-h
fileName: capi-media-asset-change-request-capi-h
lang: cn
section: "指南与API参考 > API参考 > 媒体 > Media Library Kit（媒体文件管理服务） > C API > 头文件"
updated: "2026-11-30 07:15:51"
---
# media_asset_change_request_capi.h

#### 概述

定义与媒体资产更改请求相关的API。提供更改资产的能力。

**库：** libmedia_asset_manager.so

**引用文件：** <multimedia/media_library/media_asset_change_request_capi.h>

**系统能力：** SystemCapability.FileManagement.PhotoAccessHelper.Core

**起始版本：** 12

**相关模块：** [MediaAssetManager](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager)

#### 汇总

#### 函数

| 名称 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest* OH_MediaAssetChangeRequest_Create(OH_MediaAsset* mediaAsset)](#oh_mediaassetchangerequest_create) | 创建[OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithUri(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ResourceType resourceType, char* fileUri)](#oh_mediaassetchangerequest_addresourcewithuri) | 通过文件uri添加资源。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithBuffer(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ResourceType resourceType, uint8_t* buffer, uint32_t length)](#oh_mediaassetchangerequest_addresourcewithbuffer) | 通过ArrayBuffer数据添加资源。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_GetWriteCacheHandler(OH_MediaAssetChangeRequest* changeRequest, int32_t* fd)](#oh_mediaassetchangerequest_getwritecachehandler) | 获取临时文件写句柄。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_SaveCameraPhoto(OH_MediaAssetChangeRequest* changeRequest, MediaLibrary_ImageFileType imageFileType)](#oh_mediaassetchangerequest_savecameraphoto) | 保存相机拍摄的照片资源。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_DiscardCameraPhoto(OH_MediaAssetChangeRequest* changeRequest)](#oh_mediaassetchangerequest_discardcameraphoto) | 丢弃相机拍摄的照片资源。 |
| [MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_Release(OH_MediaAssetChangeRequest* changeRequest)](#oh_mediaassetchangerequest_release) | 释放[OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |

#### 函数说明

#### OH_MediaAssetChangeRequest_Create()

```
OH_MediaAssetChangeRequest* OH_MediaAssetChangeRequest_Create(OH_MediaAsset* mediaAsset)
```

**描述**

创建[OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAsset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)* mediaAsset | [OH_MediaAsset](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaasset)实例。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* | 返回一个指向OH_MediaAssetChangeRequest实例的指针，如果创建失败则返回NULL指针。 |

#### OH_MediaAssetChangeRequest_AddResourceWithUri()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithUri(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ResourceType resourceType, char* fileUri)
```

**描述**

通过文件uri添加资源。

**起始版本：** 13

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | 要添加的资源的[MediaLibrary_ResourceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype)。 |
| char* fileUri | 文件uri。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 MEDIA_LIBRARY_NO_SUCH_FILE：文件不存在。 MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR：内部系统错误。 MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED：不支持该操作。 |

#### OH_MediaAssetChangeRequest_AddResourceWithBuffer()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_AddResourceWithBuffer(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ResourceType resourceType, uint8_t* buffer, uint32_t length)
```

**描述**

通过ArrayBuffer数据添加资源。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |
| [MediaLibrary_ResourceType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_resourcetype) resourceType | 要添加的资源的类型。 |
| uint8_t* buffer | 要添加的数据缓冲区。 |
| uint32_t length | 数据缓冲区的长度，单位：字节（Byte）。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR：内部系统错误。 MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED：不支持该操作。 |

#### OH_MediaAssetChangeRequest_GetWriteCacheHandler()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_GetWriteCacheHandler(OH_MediaAssetChangeRequest* changeRequest,int32_t* fd)
```

**描述**

获取临时文件写句柄。

**需要权限：** ohos.permission.WRITE_IMAGEVIDEO

**起始版本：** 13

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |
| int32_t* fd | 输出参数，用于获取临时文件的写句柄，通过该句柄可以向临时文件写入数据。使用完毕后请及时关闭句柄，避免资源泄漏。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR：内部系统错误。 MEDIA_LIBRARY_PERMISSION_DENIED：没有权限。 MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED：不支持该操作。 |

#### OH_MediaAssetChangeRequest_SaveCameraPhoto()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_SaveCameraPhoto(OH_MediaAssetChangeRequest* changeRequest,MediaLibrary_ImageFileType imageFileType)
```

**描述**

保存相机拍摄的照片资源。

- 非YUV拍摄模式下，照片资源保存的编码格式与Camera_Format中的编码格式保持一致。
- YUV拍摄模式下，该接口根据MediaLibrary_ImageFileType将YUV对象编码保存为指定格式。
- 当该接口与OH_MediaAssetChangeRequest_AddResourceWithUri或OH_MediaAssetChangeRequest_AddResourceWithBuffer组合使用时，照片资源保存的编码格式与OH_MediaAssetChangeRequest_AddResourceWithUri或OH_MediaAssetChangeRequest_AddResourceWithBuffer添加资源的编码格式保持一致。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |
| [MediaLibrary_ImageFileType](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_imagefiletype) imageFileType | 要保存的照片的图像文件类型。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR：内部系统错误。 MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED：不支持该操作。 |

#### OH_MediaAssetChangeRequest_DiscardCameraPhoto()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_DiscardCameraPhoto(OH_MediaAssetChangeRequest* changeRequest)
```

**描述**

丢弃相机拍摄的照片资源。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 MEDIA_LIBRARY_INTERNAL_SYSTEM_ERROR：内部系统错误。 MEDIA_LIBRARY_OPERATION_NOT_SUPPORTED：不支持该操作。 |

#### OH_MediaAssetChangeRequest_Release()

```
MediaLibrary_ErrorCode OH_MediaAssetChangeRequest_Release(OH_MediaAssetChangeRequest* changeRequest)
```

**描述**

释放[OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。

**起始版本：** 12

**参数：**

| 参数项 | 描述 |
| --- | --- |
| [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)* changeRequest | [OH_MediaAssetChangeRequest](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-mediaassetmanager-oh-mediaassetchangerequest)实例。 |

**返回：**

| 类型 | 说明 |
| --- | --- |
| [MediaLibrary_ErrorCode](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/capi-media-asset-base-capi-h#medialibrary_errorcode) | MEDIA_LIBRARY_OK：方法调用成功。 MEDIA_LIBRARY_PARAMETER_ERROR：参数错误。可能的原因： 1. 未指定强制参数。 2. 参数类型不正确。 3. 参数验证失败。 |
