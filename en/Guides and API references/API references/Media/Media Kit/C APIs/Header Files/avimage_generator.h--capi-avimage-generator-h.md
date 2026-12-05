---
title: "avimage_generator.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimage-generator-h
fileName: capi-avimage-generator-h
lang: en
section: "Guides and API references > API references > Media > Media Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:00"
---
# avimage_generator.h

#### Overview

The file declares the AVImageGenerator APIs. You can use the APIs to extract video frames at given time points from videos.

**File to include**: <multimedia/player_framework/avimage_generator.h>

**Library**: libavimage_generator.so

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Related module**: [AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator-oh-avimagegenerator) | OH_AVImageGenerator | Defines the type used for generating video frames at given time points. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_AVImageGenerator* OH_AVImageGenerator_Create(void)](#oh_avimagegenerator_create) | Creates an OH_AVImageGenerator instance, which is used to generate video frames at given time points. |
| [OH_AVErrCode OH_AVImageGenerator_SetFDSource(OH_AVImageGenerator* generator, int32_t fd, int64_t offset, int64_t size)](#oh_avimagegenerator_setfdsource) | Sets a data source based on the media file descriptor. |
| [OH_AVErrCode OH_AVImageGenerator_FetchFrameByTime(OH_AVImageGenerator* generator, int64_t timeUs, OH_AVImageGenerator_QueryOptions options, OH_PixelmapNative** pixelMap)](#oh_avimagegenerator_fetchframebytime) | Extracts a video frame at a given time from a video. This function must be called after [OH_AVImageGenerator_SetFDSource](#oh_avimagegenerator_setfdsource). |
| [OH_AVErrCode OH_AVImageGenerator_Release(OH_AVImageGenerator* generator)](#oh_avimagegenerator_release) | Releases the resources used by the OH_AVImageGenerator instance and destroys the instance. |

#### Function Description

#### OH_AVImageGenerator_Create()

```
OH_AVImageGenerator* OH_AVImageGenerator_Create(void)
```

**Description**

Creates an OH_AVImageGenerator instance, which is used to generate video frames at given time points.

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator-oh-avimagegenerator)* | Pointer to the **OH_AVImageGenerator** instance if created successfully; null pointer otherwise. |

#### OH_AVImageGenerator_SetFDSource()

```
OH_AVErrCode OH_AVImageGenerator_SetFDSource(OH_AVImageGenerator* generator, int32_t fd, int64_t offset, int64_t size)
```

**Description**

Sets a data source based on the media file descriptor.

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator-oh-avimagegenerator)* generator | Pointer to the OH_AVImageGenerator instance. |
| int32_t fd | File descriptor of the media source. |
| int64_t offset | Offset of the media source in the file descriptor. |
| int64_t size | Size of the media source. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **generator** is nullptr or a parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is forbidden. **AV_ERR_NO_MEMORY**: Internal memory allocation failed. |

#### OH_AVImageGenerator_FetchFrameByTime()

```
OH_AVErrCode OH_AVImageGenerator_FetchFrameByTime(OH_AVImageGenerator* generator, int64_t timeUs, OH_AVImageGenerator_QueryOptions options, OH_PixelmapNative** pixelMap)
```

**Description**

Extracts a video frame at a given time from a video.

This function must be called after [OH_AVImageGenerator_SetFDSource](#oh_avimagegenerator_setfdsource).

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator-oh-avimagegenerator)* generator | Pointer to the OH_AVImageGenerator instance. |
| int64_t timeUs | Time point of the video frame to be extracted in the video, in μs. |
| [OH_AVImageGenerator_QueryOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimage-generator-base-h#oh_avimagegenerator_queryoptions) options | Options that specify how to search for video frames based on the given time points. |
| [OH_PixelmapNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-nativemodule-oh-pixelmapnative)** pixelMap | Double pointer to the video frame object obtained. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **generator** is nullptr or a parameter is invalid. **AV_ERR_OPERATE_NOT_PERMIT**: The operation is forbidden. **AV_ERR_UNSUPPORTED_FORMAT**: The format is not supported. **AV_ERR_NO_MEMORY**: Internal memory allocation failed. |

#### OH_AVImageGenerator_Release()

```
OH_AVErrCode OH_AVImageGenerator_Release(OH_AVImageGenerator* generator)
```

**Description**

Releases the resources used by the OH_AVImageGenerator instance and destroys the instance.

**System capability**: SystemCapability.Multimedia.Media.AVImageGenerator

**Since**: 18

**Parameters**

| Parameter | Description |
| --- | --- |
| [OH_AVImageGenerator](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-avimagegenerator-oh-avimagegenerator)* generator | Pointer to the OH_AVImageGenerator instance. |

**Return value**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The input parameter **generator** is nullptr or a parameter is invalid. |
