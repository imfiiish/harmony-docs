---
title: "avmetadata_extractor.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h
fileName: capi-avmetadata-extractor-h
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:03"
---
# avmetadata_extractor.h

#### Overview

The file declares the AVMetadataExtractor APIs. You can use the APIs to obtain metadata from media assets.

**File to include**: <multimedia/player_framework/avmetadata_extractor.h>

**Library**: libavmetadata_extractor.so

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Related module**: [AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) | OH_AVMetadataExtractor | Describes the OH_AVMetadataExtractor. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_AVMetadataExtractor_OutputParam* OH_AVMetadataExtractor_OutputParam_Create()](#oh_avmetadataextractor_outputparam_create) | Creates an **OH_AVMetadataExtractor_OutputParam** instance. |
| [void OH_AVMetadataExtractor_OutputParam_Destroy(OH_AVMetadataExtractor_OutputParam* outputParam)](#oh_avmetadataextractor_outputparam_destroy) | Releases the **OH_AVMetadataExtractor_OutputParam** instance. |
| [bool OH_AVMetadataExtractor_OutputParam_SetSize(OH_AVMetadataExtractor_OutputParam* outputParam, int32_t width, int32_t height)](#oh_avmetadataextractor_outputparam_setsize) | Sets the expected output size of the **OH_AVMetadataExtractor_OutputParam** instance. If **width** or **height** is less than 0, the original width or height is used. If **width** or **height** is 0, the aspect ratio is maintained and the image is scaled proportionally. If both **width** and **height** are greater than 0, they are used to scale the image. |
| [OH_AVErrCode OH_AVMetadataExtractor_FetchFrameByTime(OH_AVMetadataExtractor *extractor, int64_t timeUs, OH_AVMedia_SeekMode seekMode, const OH_AVMetadataExtractor_OutputParam* outputParam, OH_PixelmapNative** pixelMap)](#oh_avmetadataextractor_fetchframebytime) | Extracts an image at a specified time point from the video source. This function must be used after resources are set. |
| [typedef void (*OH_AVMetadataExtractor_OnFrameFetched)(OH_AVMetadataExtractor *extractor, const OH_AVMetadataExtractor_FrameInfo* frameInfo, OH_AVErrCode code, void* userData)](#oh_avmetadataextractor_onframefetched) | Defines a callback used to obtain the frames captured by **AVMetadataExtractor**. Note: **frameInfo** is automatically released after the callback. However, you need to use [OH_PixelmapNative_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_destroy) to release **frameInfo.image** to avoid memory leaks. |
| [OH_AVErrCode OH_AVMetadataExtractor_FetchFramesByTimes(OH_AVMetadataExtractor *extractor, int64_t timesUs[], uint16_t timesUsSize, OH_AVMedia_SeekMode seekMode, const OH_AVMetadataExtractor_OutputParam* outputParam, OH_AVMetadataExtractor_OnFrameFetched onFrameInfoCallback, void* userData)](#oh_avmetadataextractor_fetchframesbytimes) | Extracts images at multiple specified time points from the video source asynchronously. This function must be used after resources are set. |
| [void OH_AVMetadataExtractor_CancelAllFetchFrames(OH_AVMetadataExtractor *extractor)](#oh_avmetadataextractor_cancelallfetchframes) | Cancels all batch image obtaining operations initiated by [OH_AVMetadataExtractor_FetchFramesByTimes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_fetchframesbytimes). If this function is called, the pending fetch operation is canceled and the result is marked as canceled in the [OH_AVMetadataExtractor_OnFrameFetched](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_onframefetched) callback. The **code** parameter of the callback returns an error code indicating the cancellation. |
| [OH_AVFormat *OH_AVMetadataExtractor_GetTrackDescription(OH_AVMetadataExtractor *extractor, uint32_t index)](#oh_avmetadataextractor_gettrackdescription) | Obtains the track description of a specified index from a media asset. This function must be used after resources are set. |
| [OH_AVFormat *OH_AVMetadataExtractor_GetCustomInfo(OH_AVMetadataExtractor *extractor)](#oh_avmetadataextractor_getcustominfo) | Obtains custom metadata from a media asset. This function must be used after resources are set. |
| [OH_AVErrCode OH_AVMetadataExtractor_SetMediaSource(OH_AVMetadataExtractor *extractor, OH_AVMediaSource *source)](#oh_avmetadataextractor_setmediasource) | Sets the media source for the extractor. |
| [OH_AVMetadataExtractor* OH_AVMetadataExtractor_Create(void)](#oh_avmetadataextractor_create) | Creates an **OH_AVMetadataExtractor** instance. |
| [OH_AVErrCode OH_AVMetadataExtractor_SetFDSource(OH_AVMetadataExtractor* extractor, int32_t fd, int64_t offset, int64_t size)](#oh_avmetadataextractor_setfdsource) | Sets a data source based on the media file descriptor. |
| [OH_AVErrCode OH_AVMetadataExtractor_FetchMetadata(OH_AVMetadataExtractor* extractor, OH_AVFormat* avMetadata)](#oh_avmetadataextractor_fetchmetadata) | Obtains metadata from a media asset. This function must be called after [OH_AVMetadataExtractor_SetFDSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_setfdsource). |
| [OH_AVErrCode OH_AVMetadataExtractor_FetchAlbumCover(OH_AVMetadataExtractor* extractor, OH_PixelmapNative** pixelMap)](#oh_avmetadataextractor_fetchalbumcover) | Obtains the cover of an audio album. This function must be called after [OH_AVMetadataExtractor_SetFDSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_setfdsource). |
| [OH_AVErrCode OH_AVMetadataExtractor_Release(OH_AVMetadataExtractor* extractor)](#oh_avmetadataextractor_release) | Releases the resources used by the **OH_AVMetadataExtractor** instance and destroys the instance. |

#### Function Description

#### OH_AVMetadataExtractor_OutputParam_Create()

```
OH_AVMetadataExtractor_OutputParam* OH_AVMetadataExtractor_OutputParam_Create()
```

**Description**

Creates an **OH_AVMetadataExtractor_OutputParam** instance.

**Since**: 23

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam) * | Pointer to the **OH_AVMetadataExtractor_OutputParam** instance. |

#### OH_AVMetadataExtractor_OutputParam_Destroy()

```
void OH_AVMetadataExtractor_OutputParam_Destroy(OH_AVMetadataExtractor_OutputParam* outputParam)
```

**Description**

Releases the **OH_AVMetadataExtractor_OutputParam** instance.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam)* outputParam | Pointer to the **OH_AVMetadataExtractor_OutputParam** instance. |

#### OH_AVMetadataExtractor_OutputParam_SetSize()

```
bool OH_AVMetadataExtractor_OutputParam_SetSize(OH_AVMetadataExtractor_OutputParam* outputParam, int32_t width, int32_t height)
```

**Description**

Sets the expected output size of the **OH_AVMetadataExtractor_OutputParam** instance. If **width** or **height** is less than 0, the original width or height is used. If **width** or **height** is 0, the aspect ratio is maintained and the image is scaled proportionally. If both **width** and **height** are greater than 0, they are used to scale the image.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam)* outputParam | Pointer to the **OH_AVMetadataExtractor_OutputParam** instance. |
| int32_t width | Expected width of the output image, which can be scaled if necessary. |
| int32_t height | Expected height of the output image, which can be scaled if necessary. |

**Return value**

| Type | Description |
| --- | --- |
| bool | **true** if the operation is successful; **false** otherwise. Possible causes: **outputParam** is a null pointer. |

#### OH_AVMetadataExtractor_FetchFrameByTime()

```
OH_AVErrCode OH_AVMetadataExtractor_FetchFrameByTime(OH_AVMetadataExtractor *extractor, int64_t timeUs, OH_AVMedia_SeekMode seekMode, const OH_AVMetadataExtractor_OutputParam* outputParam, OH_PixelmapNative** pixelMap)
```

**Description**

Extracts an image at a specified time point from the video source. This function must be used after resources are set.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| int64_t timeUs | Time (in microseconds) at which an image is extracted from the video resource. |
| [OH_AVMedia_SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmedia-base-h#oh_avmedia_seekmode) seekMode | Seek mode that defines the relationship between the specified time and the key frame. For details, see [OH_AVMedia_SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmedia-base-h#oh_avmedia_seekmode). |
| [const OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam)* outputParam | Output parameter of the image, for example, the height or width of the image. For details, see [OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam). If this parameter is a null pointer, the original size of the video is used. Note: You need to use [OH_PixelmapNative_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_destroy) to release the pixel map after using it. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)** pixelMap | Used to receive images extracted from the video source. For details, see [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative). |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | Execution result of the function. **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is not allowed. **AV_ERR_UNSUPPORTED_FORMAT**: The format is not supported. **AV_ERR_SERVICE_DIED**: The service is terminated. **AV_ERR_IO_CLEARTEXT_NOT_PERMITTED**: Plaintext HTTP traffic is not allowed. |

#### OH_AVMetadataExtractor_OnFrameFetched()

```
typedef void (*OH_AVMetadataExtractor_OnFrameFetched)(OH_AVMetadataExtractor *extractor, const OH_AVMetadataExtractor_FrameInfo* frameInfo, OH_AVErrCode code, void* userData)
```

**Description**

Defines a callback used to obtain the frames captured by **AVMetadataExtractor**. Note: **frameInfo** is automatically released after the callback. However, you need to use [OH_PixelmapNative_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapnative_destroy) to release **frameInfo.image** to avoid memory leaks.

**Since**: 23

#### OH_AVMetadataExtractor_FetchFramesByTimes()

```
OH_AVErrCode OH_AVMetadataExtractor_FetchFramesByTimes(OH_AVMetadataExtractor *extractor, int64_t timesUs[], uint16_t timesUsSize, OH_AVMedia_SeekMode seekMode, const OH_AVMetadataExtractor_OutputParam* outputParam, OH_AVMetadataExtractor_OnFrameFetched onFrameInfoCallback, void* userData)
```

**Description**

Extracts images at multiple specified time points from the video source asynchronously. This function must be used after resources are set.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| int64_t timesUs[] | Time point array (in microseconds) when images are extracted from the video source. |
| uint16_t timesUsSize | Length of the time point array. |
| [OH_AVMedia_SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmedia-base-h#oh_avmedia_seekmode) seekMode | Seek mode that defines the relationship between the specified time and the key frame. For details, see [OH_AVMedia_SeekMode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmedia-base-h#oh_avmedia_seekmode). |
| [const OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam)* outputParam | Output parameter of the image, for example, the height or width of the image. For details, see [OH_AVMetadataExtractor_OutputParam](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor-outputparam). If this parameter is a null pointer, the original video size is used for the obtained frame. |
| [OH_AVMetadataExtractor_OnFrameFetched](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_onframefetched) onFrameInfoCallback | Callback function invoked after each frame is extracted or fails to be extracted. |
| void* userData | Pointer to the user-defined data passed to the callback function. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | Execution result of the function. **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter is invalid. **AV_ERR_SERVICE_DIED**: The service is terminated. **AV_ERR_IO_CLEARTEXT_NOT_PERMITTED**: Plaintext HTTP traffic is not allowed. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is not allowed. This error code is returned by **onFrameInfoCallback**. **AV_ERR_UNSUPPORTED_FORMAT**: The format is not supported. This error code is returned by **onFrameInfoCallback**. **AV_ERR_TIMEOUT**: The execution times out. This error code is returned by **onFrameInfoCallback**. |

#### OH_AVMetadataExtractor_CancelAllFetchFrames()

```
void OH_AVMetadataExtractor_CancelAllFetchFrames(OH_AVMetadataExtractor *extractor)
```

**Description**

Cancels all batch image obtaining operations initiated by [OH_AVMetadataExtractor_FetchFramesByTimes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_fetchframesbytimes). If this function is called, the pending fetch operation is canceled and the result is marked as canceled in the [OH_AVMetadataExtractor_OnFrameFetched](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_onframefetched) callback. The **code** parameter of the callback returns an error code indicating the cancellation.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |

#### OH_AVMetadataExtractor_GetTrackDescription()

```
OH_AVFormat *OH_AVMetadataExtractor_GetTrackDescription(OH_AVMetadataExtractor *extractor, uint32_t index)
```

**Description**

Obtains the track description of a specified index from a media asset. This function must be used after resources are set.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| uint32_t index | Index of the track description to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVFormat *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat) | Pointer to the **OH_AVFormat** instance that contains the track description if the operation is successful; null pointer otherwise. The possible causes of an operation failure are as follows: 1. **extractor** is a null pointer. 2. The media source is not set. 3. The format is not supported. Note: You need to use [OH_AVFormat_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avformat-h#oh_avformat_destroy) to release the **OH_AVFormat** instance after using it. |

#### OH_AVMetadataExtractor_GetCustomInfo()

```
OH_AVFormat *OH_AVMetadataExtractor_GetCustomInfo(OH_AVMetadataExtractor *extractor)
```

**Description**

Obtains custom metadata from a media asset. This function must be used after resources are set.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVFormat *](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat) | Pointer to the **OH_AVFormat** instance that contains custom metadata if the operation is successful; null pointer otherwise. The possible causes of an operation failure are as follows: 1. **extractor** is a null pointer. 2. The media source is not set. 3. The custom information is not found. Note: You need to use [OH_AVFormat_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avformat-h#oh_avformat_destroy) to release the **OH_AVFormat** instance after using it. |

#### OH_AVMetadataExtractor_SetMediaSource()

```
OH_AVErrCode OH_AVMetadataExtractor_SetMediaSource(OH_AVMetadataExtractor *extractor, OH_AVMediaSource *source)
```

**Description**

Sets the media source for the extractor.

**Since**: 23

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor) *extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| [OH_AVMediaSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmedia-source-oh-avmediasource) *source | Media source to be set. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | Execution result of the function. **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input **extractor** is a null pointer or the **source** is invalid. |

#### OH_AVMetadataExtractor_Create()

```
OH_AVMetadataExtractor* OH_AVMetadataExtractor_Create(void)
```

**Description**

Creates an **OH_AVMetadataExtractor** instance.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor)* | Pointer to the **OH_AVMetadataExtractor** instance created if the operation is successful; nullptr otherwise. Possible cause of failures: **HstEngineFactory::CreateAVMetadataHelperEngine** fails to run. |

#### OH_AVMetadataExtractor_SetFDSource()

```
OH_AVErrCode OH_AVMetadataExtractor_SetFDSource(OH_AVMetadataExtractor* extractor, int32_t fd, int64_t offset, int64_t size)
```

**Description**

Sets a data source based on the media file descriptor.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor)* extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| int32_t fd | File descriptor of the media source. |
| int64_t offset | Offset of the media source in the file descriptor. |
| int64_t size | Size of the media source. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **extractor** is nullptr or a parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is forbidden. **AV_ERR_NO_MEMORY**: Internal memory allocation failed. |

#### OH_AVMetadataExtractor_FetchMetadata()

```
OH_AVErrCode OH_AVMetadataExtractor_FetchMetadata(OH_AVMetadataExtractor* extractor, OH_AVFormat* avMetadata)
```

**Description**

Obtains metadata from a media asset.

This function must be called after [OH_AVMetadataExtractor_SetFDSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_setfdsource).

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor)* extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| [OH_AVFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat)* avMetadata | Pointer to the **OH_AVFormat** instance, which contains the obtained metadata. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **extractor** is nullptr or a parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is forbidden. **AV_ERR_UNSUPPORTED_FORMAT**: The format is not supported. **AV_ERR_NO_MEMORY**: Internal memory allocation failed. **AV_ERR_IO_CLEARTEXT_NOT_PERMITTED**: (Added in API version 23) HTTP plaintext traffic is not allowed. |

#### OH_AVMetadataExtractor_FetchAlbumCover()

```
OH_AVErrCode OH_AVMetadataExtractor_FetchAlbumCover(OH_AVMetadataExtractor* extractor, OH_PixelmapNative** pixelMap)
```

**Description**

Obtains the cover of an audio album.

This function must be called after [OH_AVMetadataExtractor_SetFDSource](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadata-extractor-h#oh_avmetadataextractor_setfdsource).

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor)* extractor | Pointer to the **OH_AVMetadataExtractor** instance. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)** pixelMap | Double pointer to the album cover obtained. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **extractor** is nullptr or a parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is forbidden. **AV_ERR_UNSUPPORTED_FORMAT**: The format is not supported. **AV_ERR_NO_MEMORY**: Internal memory allocation failed. |

#### OH_AVMetadataExtractor_Release()

```
OH_AVErrCode OH_AVMetadataExtractor_Release(OH_AVMetadataExtractor* extractor)
```

**Description**

Releases the resources used by the **OH_AVMetadataExtractor** instance and destroys the instance.

**System capability**: SystemCapability.Multimedia.Media.AVMetadataExtractor

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVMetadataExtractor](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avmetadataextractor-oh-avmetadataextractor)* extractor | Pointer to the **OH_AVMetadataExtractor** instance. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **extractor** is nullptr or a parameter is invalid. |
