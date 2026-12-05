---
title: "native_avbuffer.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avbuffer-h
fileName: capi-native-avbuffer-h
lang: en
section: "Guides and API references > API references > Media > AVCodec Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:14"
---
# native_avbuffer.h

#### Overview

The file declares the functions of the media struct AVBuffer.

**File to include**: <multimedia/player_framework/native_avbuffer.h>

**Library**: libnative_media_core.so

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Related module**: [Core](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core)

**Sample**: [AVCodec](https://gitcode.com/openharmony/applications_app_samples/tree/master/code/BasicFeature/Media/AVCodec)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) | OH_AVBuffer | Describes a native object for the media memory interface. |
| [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer) | OH_NativeBuffer | Describes a native object for the graphics memory interface. |

#### Functions

| Name | Description |
| --- | --- |
| [OH_AVBuffer *OH_AVBuffer_Create(int32_t capacity)](#oh_avbuffer_create) | Creates an OH_AVBuffer instance. You must call [OH_AVBuffer_Destroy](#oh_avbuffer_destroy) to manually release the OH_AVBuffer instance returned. |
| [OH_AVErrCode OH_AVBuffer_Destroy(OH_AVBuffer *buffer)](#oh_avbuffer_destroy) | Releases an OH_AVBuffer instance. A buffer cannot be destroyed repeatedly. |
| [OH_AVErrCode OH_AVBuffer_GetBufferAttr(OH_AVBuffer *buffer, OH_AVCodecBufferAttr *attr)](#oh_avbuffer_getbufferattr) | Obtains the basic attributes, including **pts**, **size**, **offset**, and **flags**, of a buffer. |
| [OH_AVErrCode OH_AVBuffer_SetBufferAttr(OH_AVBuffer *buffer, const OH_AVCodecBufferAttr *attr)](#oh_avbuffer_setbufferattr) | Sets the basic attributes, including **pts**, **size**, **offset**, and **flags**, of a buffer. |
| [OH_AVFormat *OH_AVBuffer_GetParameter(OH_AVBuffer *buffer)](#oh_avbuffer_getparameter) | Obtains parameters except basic attributes of a buffer. The information is carried in an OH_AVFormat instance. You must call [OH_AVFormat_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avformat-h#oh_avformat_destroy) to manually release the OH_AVFormat instance returned. |
| [OH_AVErrCode OH_AVBuffer_SetParameter(OH_AVBuffer *buffer, const OH_AVFormat *format)](#oh_avbuffer_setparameter) | Sets parameters except basic attributes of a buffer. The information is carried in an OH_AVFormat instance. |
| [uint8_t *OH_AVBuffer_GetAddr(OH_AVBuffer *buffer)](#oh_avbuffer_getaddr) | Obtains the virtual address of a data buffer. |
| [int32_t OH_AVBuffer_GetCapacity(OH_AVBuffer *buffer)](#oh_avbuffer_getcapacity) | Obtains the capacity (in bytes) of a buffer. |
| [OH_NativeBuffer *OH_AVBuffer_GetNativeBuffer(OH_AVBuffer *buffer)](#oh_avbuffer_getnativebuffer) | Obtains the pointer to an OH_NativeBuffer instance. You must call [OH_NativeBuffer_Unreference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h#oh_nativebuffer_unreference) to manually release the OH_NativeBuffer instance returned. |

#### Function Description

#### OH_AVBuffer_Create()

```
OH_AVBuffer *OH_AVBuffer_Create(int32_t capacity)
```

**Description**

Creates an OH_AVBuffer instance. You must call [OH_AVBuffer_Destroy](#oh_avbuffer_destroy) to manually release the OH_AVBuffer instance returned.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| int32_t capacity | Size of the created memory, in bytes. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) * | Pointer to the OH_AVBuffer instance created. If the operation fails, NULL is returned. The possible causes of an operation failure are as follows: 1. The value of **capacity** is less than or equal to **0**. 2. An internal error occurs, or the system does not have resources. |

#### OH_AVBuffer_Destroy()

```
OH_AVErrCode OH_AVBuffer_Destroy(OH_AVBuffer *buffer)
```

**Description**

Releases an OH_AVBuffer instance. A buffer cannot be destroyed repeatedly.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The value of **buffer** is nullptr or fails format verification. **AV_ERR_OPERATE_NOT_PERMIT**: The input buffer is not created by the user. |

#### OH_AVBuffer_GetBufferAttr()

```
OH_AVErrCode OH_AVBuffer_GetBufferAttr(OH_AVBuffer *buffer, OH_AVCodecBufferAttr *attr)
```

**Description**

Obtains the basic attributes, including **pts**, **size**, **offset**, and **flags**, of a buffer.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |
| [OH_AVCodecBufferAttr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avcodecbufferattr) *attr | Pointer to an OH_AVCodecBufferAttr instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The possible causes are as follows: 1. The value of **buffer** or **attr** is nullptr. 2. The value of **buffer** fails parameter structure verification. |

#### OH_AVBuffer_SetBufferAttr()

```
OH_AVErrCode OH_AVBuffer_SetBufferAttr(OH_AVBuffer *buffer, const OH_AVCodecBufferAttr *attr)
```

**Description**

Sets the basic attributes, including **pts**, **size**, **offset**, and **flags**, of a buffer.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |
| [const OH_AVCodecBufferAttr](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avcodecbufferattr) *attr | Pointer to an OH_AVCodecBufferAttr instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The possible causes are as follows: 1. The value of **buffer** or **attr** is nullptr. 2. The value of **buffer** fails parameter structure verification. 3. The memory size or offset of the buffer is invalid. |

#### OH_AVBuffer_GetParameter()

```
OH_AVFormat *OH_AVBuffer_GetParameter(OH_AVBuffer *buffer)
```

**Description**

Obtains parameters except basic attributes of a buffer. The information is carried in an OH_AVFormat instance. You must call [OH_AVFormat_Destroy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avformat-h#oh_avformat_destroy) to manually release the OH_AVFormat instance returned.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat) * | If the operation is successful, the pointer to the OH_AVFormat instance is returned. Otherwise, NULL is returned. The possible causes are as follows: 1. **buffer** is nullptr. 2. **meta** of **buffer** is nullptr. 3. **buffer** fails structure verification. |

#### OH_AVBuffer_SetParameter()

```
OH_AVErrCode OH_AVBuffer_SetParameter(OH_AVBuffer *buffer, const OH_AVFormat *format)
```

**Description**

Sets parameters except basic attributes of a buffer. The information is carried in an OH_AVFormat instance.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |
| [const OH_AVFormat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avformat) *format | Pointer to an OH_AVFormat instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_AVErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-averrors-h#oh_averrcode) | **AV_ERR_OK**: The operation is successful. **AV_ERR_INVALID_VAL**: The possible causes are as follows: 1. The value of **buffer** or **format** is nullptr. 2. The meta of the buffer is nullptr. 3. The value of **buffer** fails parameter structure verification. |

#### OH_AVBuffer_GetAddr()

```
uint8_t *OH_AVBuffer_GetAddr(OH_AVBuffer *buffer)
```

**Description**

Obtains the virtual address of a data buffer.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |

**Returns**

| Type | Description |
| --- | --- |
| uint8_t * | Virtual address. If the operation fails, NULL is returned. The possible causes of an operation failure are as follows: 1. The value of **buffer** is a null pointer. 2. The value of **OH_AVBuffer** fails parameter structure verification. 3. An internal error occurs. |

#### OH_AVBuffer_GetCapacity()

```
int32_t OH_AVBuffer_GetCapacity(OH_AVBuffer *buffer)
```

**Description**

Obtains the capacity (in bytes) of a buffer.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Capacity. If the operation fails, **-1** is returned. The possible causes of an operation failure are as follows: 1. The value of **buffer** is a null pointer. 2. The value of **OH_AVBuffer** fails parameter structure verification. 3. An internal error occurs. |

#### OH_AVBuffer_GetNativeBuffer()

```
OH_NativeBuffer *OH_AVBuffer_GetNativeBuffer(OH_AVBuffer *buffer)
```

**Description**

Obtains the pointer to an OH_NativeBuffer instance. You must call [OH_NativeBuffer_Unreference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-buffer-h#oh_nativebuffer_unreference) to manually release the OH_NativeBuffer instance returned.

**System capability**: SystemCapability.Multimedia.Media.Core

**Since**: 11

**Parameters**

| Name | Description |
| --- | --- |
| [OH_AVBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-core-oh-avbuffer) *buffer | Pointer to an OH_AVBuffer instance. |

**Returns**

| Type | Description |
| --- | --- |
| [OH_NativeBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-nativebuffer) * | Pointer to the OH_NativeBuffer instance created. If the operation fails, NULL is returned. The possible causes of an operation failure are as follows: 1. The value of **buffer** is a null pointer. 2. The value of **OH_AVBuffer** fails parameter structure verification. 3. An internal error occurs. |
