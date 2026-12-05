---
title: "image_source_mdk.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h
fileName: capi-image-source-mdk-h
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:30"
---
# image_source_mdk.h

#### Overview

The file declares the APIs used to decode an image source into a PixelMap.

**Library**: libimage_source_ndk.z.so

**System capability:** SystemCapability.Multimedia.Image.ImageSource

**File to include**: <multimedia/image_framework/image_source_mdk.h>

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OhosImageRegion](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimageregion) | - | Describes the region of an image source to decode. It is a member variable of [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops). |
| [ImageSourceNative_](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-) | ImageSourceNative | Describes an image source object at the native layer. |
| [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) | - | Describes the image source options. It is used in [OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd), [OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata), and [OH_ImageSource_CreateIncremental](#oh_imagesource_createincremental). |
| [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops) | - | Describes the options for decoding an image source. It is used in [OH_ImageSource_CreatePixelMap](#oh_imagesource_createpixelmap) and [OH_ImageSource_CreatePixelMapList](#oh_imagesource_createpixelmaplist). |
| [OhosImageSourceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceinfo) | - | Describes the image source information, which is obtained by calling [OH_ImageSource_GetImageInfo](#oh_imagesource_getimageinfo). |
| [OhosImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesource) | - | Describes the input resource of an image source. Only one type of resource is accepted at a time. The image source is obtained by calling [OH_ImageSource_CreateFromUri](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromfd), or [OH_ImageSource_CreateFromData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-source-mdk-h#oh_imagesource_createfromdata). |
| [OhosImageSourceDelayTimeList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcedelaytimelist) | - | Describes the delay time list of an image source. The delay time list is obtained by calling [OH_ImageSource_GetDelayTime](#oh_imagesource_getdelaytime). |
| [OhosImageSourceSupportedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat) | - | Describes the format string supported by an image source. It is used in [OhosImageSourceSupportedFormatList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist) and [OH_ImageSource_GetSupportedFormats](#oh_imagesource_getsupportedformats). |
| [OhosImageSourceSupportedFormatList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist) | - | Describes the format string list supported by an image source. It is obtained by calling [OH_ImageSource_GetSupportedFormats](#oh_imagesource_getsupportedformats). |
| [OhosImageSourceProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty) | - | Describes the property string (in key-value format) of an image source. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). |
| [OhosImageSourceUpdateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceupdatedata) | - | Describes the update data option of the image source. It is obtained by calling [OH_ImageSource_UpdateData](#oh_imagesource_updatedata). |

#### Functions

| Name | Description |
| --- | --- |
| [int32_t OH_ImageSource_Create(napi_env env, struct OhosImageSource* src, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_create) | Creates an ImageSource object at the JavaScript native layer based on the specified OhosImageSource and OhosImageSourceOps structs. |
| [int32_t OH_ImageSource_CreateFromUri(napi_env env, char* uri, size_t size, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createfromuri) | Creates an ImageSource object at the JavaScript native layer based on the specified URI and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct. |
| [int32_t OH_ImageSource_CreateFromFd(napi_env env, int32_t fd, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createfromfd) | Creates an ImageSource object at the JavaScript native layer based on the specified file descriptor and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct. |
| [int32_t OH_ImageSource_CreateFromData(napi_env env, uint8_t* data, size_t dataSize, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createfromdata) | Creates an ImageSource object at the JavaScript native layer based on the specified image source buffer (defined by **data**) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct. |
| [int32_t OH_ImageSource_CreateFromRawFile(napi_env env, RawFileDescriptor rawFile, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createfromrawfile) | Creates an ImageSource object at the JavaScript native layer based on the specified [RawFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfiledescriptor) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) structs. |
| [int32_t OH_ImageSource_CreateIncremental(napi_env env, struct OhosImageSource* source, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createincremental) | Obtains an incremental JavaScript native API **ImageSource** object through the [OhosImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesource) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) structs. The image data should be updated through [OH_ImageSource_UpdateData()](#oh_imagesource_updatedata). |
| [int32_t OH_ImageSource_CreateIncrementalFromData(napi_env env, uint8_t* data, size_t dataSize, struct OhosImageSourceOps* ops, napi_value *res)](#oh_imagesource_createincrementalfromdata) | Creates an ImageSource object of the incremental type at the JavaScript native layer based on the specified image source buffer (defined by **data**) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct. The image data is updated through [OH_ImageSource_UpdateData()](#oh_imagesource_updatedata). |
| [int32_t OH_ImageSource_GetSupportedFormats(struct OhosImageSourceSupportedFormatList* res)](#oh_imagesource_getsupportedformats) | Obtains all supported decoding formats. |
| [ImageSourceNative* OH_ImageSource_InitNative(napi_env env, napi_value source)](#oh_imagesource_initnative) | Converts an ImageSource object at the JavaScript native layer into an [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-) object. |
| [int32_t OH_ImageSource_CreatePixelMap(const ImageSourceNative* native, struct OhosImageDecodingOps* ops, napi_value *res)](#oh_imagesource_createpixelmap) | Decodes an ImageSourceNative object to obtain a PixelMap object at the JavaScript native layer based on the specified [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops) struct. |
| [int32_t OH_ImageSource_CreatePixelMapList(const ImageSourceNative* native, struct OhosImageDecodingOps* ops, napi_value *res)](#oh_imagesource_createpixelmaplist) | Decodes an ImageSourceNative object to obtain all PixelMap objects at the JavaScript native layer based on the specified [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops) struct. |
| [int32_t OH_ImageSource_GetDelayTime(const ImageSourceNative* native, struct OhosImageSourceDelayTimeList* res)](#oh_imagesource_getdelaytime) | Obtains the delay time list from an ImageSourceNative object (such as GIF image source). |
| [int32_t OH_ImageSource_GetFrameCount(const ImageSourceNative* native, uint32_t *res)](#oh_imagesource_getframecount) | Obtains the number of frames from an ImageSourceNative object. |
| [int32_t OH_ImageSource_GetImageInfo(const ImageSourceNative* native, int32_t index, struct OhosImageSourceInfo* info)](#oh_imagesource_getimageinfo) | Obtains image source information from an ImageSourceNative object by index. |
| [int32_t OH_ImageSource_GetImageProperty(const ImageSourceNative* native, struct OhosImageSourceProperty* key, struct OhosImageSourceProperty* value)](#oh_imagesource_getimageproperty) | Obtains the value of an image property from an ImageSourceNative object. |
| [int32_t OH_ImageSource_ModifyImageProperty(const ImageSourceNative* native, struct OhosImageSourceProperty* key, struct OhosImageSourceProperty* value)](#oh_imagesource_modifyimageproperty) | Modifies the value of an image property of an ImageSourceNative object. |
| [int32_t OH_ImageSource_UpdateData(const ImageSourceNative* native, struct OhosImageSourceUpdateData* data)](#oh_imagesource_updatedata) | Updates the data of an ImageSourceNative object. |
| [int32_t OH_ImageSource_Release(ImageSourceNative* native)](#oh_imagesource_release) | Releases an **ImageSourceNative** object. |

#### Variables

| Name | Description |
| --- | --- |
| const char* OHOS_IMAGE_PROPERTY_BITS_PER_SAMPLE = "BitsPerSample" | Pointer to bits per sample, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_ORIENTATION = "Orientation" | Pointer to the orientation, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_IMAGE_LENGTH = "ImageLength" | Pointer to the image length, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_IMAGE_WIDTH = "ImageWidth" | Pointer to the image width, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_GPS_LATITUDE = "GPSLatitude" | Pointer to the GPS latitude, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_GPS_LONGITUDE = "GPSLongitude" | Pointer to the GPS longitude, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_GPS_LATITUDE_REF = "GPSLatitudeRef" | Pointer to the GPS latitude reference information, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_GPS_LONGITUDE_REF = "GPSLongitudeRef" | Pointer to the GPS longitude reference information, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_DATE_TIME_ORIGINAL = "DateTimeOriginal" | Pointer to the created date and time, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_EXPOSURE_TIME = "ExposureTime" | Pointer to the exposure time, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_SCENE_TYPE = "SceneType" | Pointer to the scene type, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_ISO_SPEED_RATINGS = "ISOSpeedRatings" | Pointer to the ISO speed ratings, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_F_NUMBER = "FNumber" | Pointer to the f-number of the image, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |
| const char* OHOS_IMAGE_PROPERTY_COMPRESSED_BITS_PER_PIXEL = "CompressedBitsPerPixel" | Pointer to the compressed bits per pixel, one of the image properties. It is used in [OH_ImageSource_GetImageProperty](#oh_imagesource_getimageproperty) and [OH_ImageSource_ModifyImageProperty](#oh_imagesource_modifyimageproperty). **Since**: 10 |

#### Function Description

#### OH_ImageSource_Create()

```
int32_t OH_ImageSource_Create(napi_env env, struct OhosImageSource* src, struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object at the JavaScript native layer based on the specified OhosImageSource and OhosImageSourceOps structs.

**Since**: 10

**Deprecated from**: 11

**Substitute**: [OH_ImageSource_CreateFromUri](#oh_imagesource_createfromuri), [OH_ImageSource_CreateFromFd](#oh_imagesource_createfromfd), and [OH_ImageSource_CreateFromData](#oh_imagesource_createfromdata)

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| struct OhosImageSource* src | Pointer to the input resource of the image source. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_SOURCE_DATA_INCOMPLETE**: The image source data is incomplete. **IMAGE_RESULT_SOURCE_DATA**: The image source data is incorrect. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_TOO_LARGE**: The image data is too large. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. **IMAGE_RESULT_FILE_DAMAGED**: The file is damaged. **IMAGE_RESULT_FILE_FD_ERROR**: The file FD is incorrect. **IMAGE_RESULT_STREAM_SIZE_ERROR**: The data stream is incorrect. **IMAGE_RESULT_SEEK_FAILED**: Failed to seek the file. **IMAGE_RESULT_PEEK_FAILED**: Failed to peek the file. **IMAGE_RESULT_FREAD_FAILED**: Failed to read the file. |

#### OH_ImageSource_CreateFromUri()

```
int32_t OH_ImageSource_CreateFromUri(napi_env env, char* uri, size_t size,struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object at the JavaScript native layer based on the specified URI and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| char* uri | Pointer to the image source URI. Only a file URI or Base64 URI is accepted. Currently, only absolute paths are supported. |
| size_t size | Length of the image source URI. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_CreateFromFd()

```
int32_t OH_ImageSource_CreateFromFd(napi_env env, int32_t fd,struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object at the JavaScript native layer based on the specified file descriptor and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| int32_t fd | Descriptor of the image source. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_CreateFromData()

```
int32_t OH_ImageSource_CreateFromData(napi_env env, uint8_t* data, size_t dataSize,struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object at the JavaScript native layer based on the specified image source buffer (defined by **data**) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| uint8_t* data | Pointer to the image source buffer. Only a formatted packet buffer or Base64 buffer is accepted. |
| size_t dataSize | Size of the image source buffer. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_CreateFromRawFile()

```
int32_t OH_ImageSource_CreateFromRawFile(napi_env env, RawFileDescriptor rawFile,struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object at the JavaScript native layer based on the specified [RawFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfiledescriptor) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) structs.

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| [RawFileDescriptor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-rawfile-rawfiledescriptor) rawFile | Descriptor of the image source resource. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_CreateIncremental()

```
int32_t OH_ImageSource_CreateIncremental(napi_env env, struct OhosImageSource* source, struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Obtains an incremental JavaScript native API **ImageSource** object through the [OhosImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesource) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) structs. The image data should be updated through [OH_ImageSource_UpdateData()](#oh_imagesource_updatedata).

**Since**: 10

**Deprecated from**: 11

**Substitute**: [OH_ImageSource_CreateIncrementalFromData](#oh_imagesource_createincrementalfromdata)

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| struct [OhosImageSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesource)* source | Pointer to the input resource of the image source. Only the buffer type is accepted. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_CreateIncrementalFromData()

```
int32_t OH_ImageSource_CreateIncrementalFromData(napi_env env, uint8_t* data, size_t dataSize,struct OhosImageSourceOps* ops, napi_value *res)
```

**Description**

Creates an ImageSource object of the incremental type at the JavaScript native layer based on the specified image source buffer (defined by **data**) and [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops) struct. The image data is updated through [OH_ImageSource_UpdateData](#oh_imagesource_updatedata).

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| uint8_t* data | Pointer to the image source buffer. Only a formatted packet buffer or Base64 buffer is accepted. |
| size_t dataSize | Size of the image source buffer. |
| struct [OhosImageSourceOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceops)* ops | Pointer to the options for creating the image source. |
| napi_value *res | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. |

#### OH_ImageSource_GetSupportedFormats()

```
int32_t OH_ImageSource_GetSupportedFormats(struct OhosImageSourceSupportedFormatList* res)
```

**Description**

Obtains all supported decoding formats.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| struct OhosImageSourceSupportedFormatList* res | Pointer to the [OhosImageSourceSupportedFormatList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformatlist) struct. This struct contains the **supportedFormatList** and **size** properties. This API needs to be called twice to correctly obtain the supported format list. In the first call, **res->supportedFormatList** needs to be left empty, and **res->size** obtains the number of supported formats. Before the second call, memory initialization must be completed. First, initialize **res->supportedFormatList** as a list containing **res->size** instances of [OhosImageSourceSupportedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat). Then, allocate memory for each [OhosImageSourceSupportedFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcesupportedformat) to ensure that its **format** property has sufficient space to obtain image format information. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_CHECK_FORMAT_ERROR**: The format check is incorrect. |

#### OH_ImageSource_InitNative()

```
ImageSourceNative* OH_ImageSource_InitNative(napi_env env, napi_value source)
```

**Description**

Converts an ImageSource object at the JavaScript native layer into an [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-) object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| napi_value source | Pointer to an ImageSource object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* | Pointer to the [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-) object. If the operation fails, a null pointer is returned. |

**See also**

[OH_ImageSource_Release](#oh_imagesource_release)

#### OH_ImageSource_CreatePixelMap()

```
int32_t OH_ImageSource_CreatePixelMap(const ImageSourceNative* native,struct OhosImageDecodingOps* ops, napi_value *res)
```

**Description**

Decodes an ImageSourceNative object to obtain a PixelMap object at the JavaScript native layer based on the specified [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops) struct.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops)* ops | Pointer to the options for decoding the image source. |
| napi_value *res | Pointer to a PixelMap object at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_CREATE_ENCODER_FAILED**: Failed to create the encoder. **IMAGE_RESULT_CHECK_FORMAT_ERROR**: The format check is incorrect. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_ERR_SHAMEM_NOT_EXIST**: The shared memory does not exist. **IMAGE_RESULT_ERR_SHAMEM_DATA_ABNORMAL**: The shared memory data is abnormal. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_MALLOC_ABNORMAL**: Image memory allocation is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_INIT_ABNORMAL**: The image input data is incorrect. **IMAGE_RESULT_CROP**: Cropping failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_ENCODE_FAILED**: Failed to add the bitmap. **IMAGE_RESULT_HW_DECODE_UNSUPPORT**: Image hardware decoding is not supported. **IMAGE_RESULT_HW_DECODE_FAILED**: Hardware decoding failed. **IMAGE_RESULT_ERR_IPC**: IPC failed. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_ALPHA_TYPE_ERROR**: The Alpha type is incorrect. **IMAGE_RESULT_ALLOCATER_TYPE_ERROR**: The buffer allocator type is incorrect. |

#### OH_ImageSource_CreatePixelMapList()

```
int32_t OH_ImageSource_CreatePixelMapList(const ImageSourceNative* native,struct OhosImageDecodingOps* ops, napi_value *res)
```

**Description**

Decodes an ImageSourceNative object to obtain all PixelMap objects at the JavaScript native layer based on the specified [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops) struct.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageDecodingOps](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagedecodingops)* ops | Pointer to the options for decoding the image source. |
| napi_value *res | Pointer to PixelMap objects at the JavaScript native layer. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_CREATE_ENCODER_FAILED**: Failed to create the encoder. **IMAGE_RESULT_CHECK_FORMAT_ERROR**: The format check is incorrect. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_ERR_SHAMEM_NOT_EXIST**: The shared memory does not exist. **IMAGE_RESULT_ERR_SHAMEM_DATA_ABNORMAL**: The shared memory data is abnormal. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_MALLOC_ABNORMAL**: Image memory allocation is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_INIT_ABNORMAL**: The image input data is incorrect. **IMAGE_RESULT_CROP**: Cropping failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_ENCODE_FAILED**: Failed to add the bitmap. **IMAGE_RESULT_HW_DECODE_UNSUPPORT**: Image hardware decoding is not supported. **IMAGE_RESULT_HW_DECODE_FAILED**: Hardware decoding failed. **IMAGE_RESULT_ERR_IPC**: IPC failed. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_ALPHA_TYPE_ERROR**: The Alpha type is incorrect. **IMAGE_RESULT_ALLOCATER_TYPE_ERROR**: The buffer allocator type is incorrect. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_GetDelayTime()

```
int32_t OH_ImageSource_GetDelayTime(const ImageSourceNative* native,struct OhosImageSourceDelayTimeList* res)
```

**Description**

Obtains the delay time list from an ImageSourceNative object (such as GIF image source).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageSourceDelayTimeList](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourcedelaytimelist)* res | Pointer to the OhosImageSourceDelayTimeList object obtained. When the input **delayTimeList** is a null pointer and **size** is **0**, the size of the delay time list is returned through **size** in **res**. To obtain the complete delay time list, a space greater than **size** is required. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_GetFrameCount()

```
int32_t OH_ImageSource_GetFrameCount(const ImageSourceNative* native, uint32_t *res)
```

**Description**

Obtains the number of frames from an ImageSourceNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| uint32_t *res | Pointer to the frame count. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_GetImageInfo()

```
int32_t OH_ImageSource_GetImageInfo(const ImageSourceNative* native, int32_t index,struct OhosImageSourceInfo* info)
```

**Description**

Obtains image source information from an ImageSourceNative object by index.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| int32_t index | Frame index of the image. |
| struct [OhosImageSourceInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceinfo)* info | Pointer to the OhosImageSourceInfo object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_GetImageProperty()

```
int32_t OH_ImageSource_GetImageProperty(const ImageSourceNative* native, struct OhosImageSourceProperty* key, struct OhosImageSourceProperty* value)
```

**Description**

Obtains the value of an image property from an ImageSourceNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageSourceProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty)* key | Pointer to the property. For details, see **OhosImageSourceProperty**. |
| struct [OhosImageSourceProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty)* value | Pointer to the OhosImageSourceProperty object obtained. If the input **value** is a null pointer and **size** is **0**, the size of the property value is returned through **size** in **value**. To obtain the complete property value, a space greater than **size** is required. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_ModifyImageProperty()

```
int32_t OH_ImageSource_ModifyImageProperty(const ImageSourceNative* native, struct OhosImageSourceProperty* key, struct OhosImageSourceProperty* value)
```

**Description**

Modifies the value of an image property of an ImageSourceNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageSourceProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty)* key | Pointer to the property. For details, see **OhosImageSourceProperty**. |
| struct [OhosImageSourceProperty](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceproperty)* value | Pointer to the new value of the property. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_DECODE_EXIF_UNSUPPORT**: EXIF decoding is not supported. **IMAGE_RESULT_PROPERTY_NOT_EXIST**: The image property does not exist. |

#### OH_ImageSource_UpdateData()

```
int32_t OH_ImageSource_UpdateData(const ImageSourceNative* native, struct OhosImageSourceUpdateData* data)
```

**Description**

Updates the data of an ImageSourceNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |
| struct [OhosImageSourceUpdateData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesourceupdatedata)* data | Pointer to the update data. For details, see **OhosImageSourceUpdateData**. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DECODE_FAILED**: Decoding failed. **IMAGE_RESULT_DECODE_HEAD_ABNORMAL**: The image decoder header is abnormal. **IMAGE_RESULT_CREATE_DECODER_FAILED**: Failed to create the decoder. **IMAGE_RESULT_CREATE_ENCODER_FAILED**: Failed to create the encoder. **IMAGE_RESULT_CHECK_FORMAT_ERROR**: The format check is incorrect. **IMAGE_RESULT_THIRDPART_SKIA_ERROR**: A Skia error occurred. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. **IMAGE_RESULT_ERR_SHAMEM_NOT_EXIST**: The shared memory does not exist. **IMAGE_RESULT_ERR_SHAMEM_DATA_ABNORMAL**: The shared memory data is abnormal. **IMAGE_RESULT_DECODE_ABNORMAL**: Image decoding is abnormal. **IMAGE_RESULT_MALLOC_ABNORMAL**: Image memory allocation is abnormal. **IMAGE_RESULT_DATA_UNSUPPORT**: Image initialization failed. **IMAGE_RESULT_INIT_ABNORMAL**: The image input data is incorrect. **IMAGE_RESULT_CROP**: Cropping failed. **IMAGE_RESULT_UNKNOWN_FORMAT**: The image format is unknown. **IMAGE_RESULT_PLUGIN_REGISTER_FAILED**: Failed to register the plugin. **IMAGE_RESULT_PLUGIN_CREATE_FAILED**: Failed to create the plugin. **IMAGE_RESULT_ENCODE_FAILED**: Failed to add the bitmap. **IMAGE_RESULT_HW_DECODE_UNSUPPORT**: Image hardware decoding is not supported. **IMAGE_RESULT_HW_DECODE_FAILED**: Hardware decoding failed. **IMAGE_RESULT_ERR_IPC**: IPC failed. **IMAGE_RESULT_INDEX_INVALID**: The index is invalid. **IMAGE_RESULT_ALPHA_TYPE_ERROR**: The Alpha type is incorrect. **IMAGE_RESULT_ALLOCATER_TYPE_ERROR**: The buffer allocator type is incorrect. |

#### OH_ImageSource_Release()

```
int32_t OH_ImageSource_Release(ImageSourceNative* native)
```

**Description**

Releases an ImageSourceNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ImageSourceNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagesourcenative-)* native | Pointer to an ImageSourceNative object. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_GET_DATA_ABNORMAL**: Failed to obtain image data. **IMAGE_RESULT_DATA_ABNORMAL**: The input image data is incorrect. |

**See also**

[OH_ImageSource_Create](#oh_imagesource_create), [OH_ImageSource_CreateIncremental](#oh_imagesource_createincremental)
