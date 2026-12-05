---
title: "image_mdk.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-h
fileName: capi-image-mdk-h
lang: en
section: "Guides and API references > API references > Media > Image Kit > C APIs > Header Files"
updated: "2026-12-02 11:54:18"
---
# image_mdk.h

#### Overview

The file declares the APIs used to access the image rectangle, size, format, and component data.

**File to include**: <multimedia/image_framework/image_mdk.h>

**Library**: libimage_ndk.z.so

**System capability**: SystemCapability.Multimedia.Image.Core

**Since**: 10

**Related module**: [Image](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OhosImageRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagerect) | - | Describes the information about an image rectangle. |
| [ImageNative_](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-) | ImageNative | Describes an image object at the native layer. |
| [OhosImageComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagecomponent) | - | Defines the image component information. |

#### Enums

| Name | Description |
| --- | --- |
| [Image Formats](#image-formats) | Enumerates the image formats. |
| [Image Color Channel Types](#image-color-channel-types) | Enumerates the image color channel types. |

#### Functions

| Name | Description |
| --- | --- |
| [ImageNative* OH_Image_InitImageNative(napi_env env, napi_value source)](#oh_image_initimagenative) | Parses the native ImageNative object from the input JavaScript Native API image object. |
| [int32_t OH_Image_ClipRect(const ImageNative* native, struct OhosImageRect* rect)](#oh_image_cliprect) | Obtains OhosImageRect of an ImageNative object. |
| [int32_t OH_Image_Size(const ImageNative* native, struct OhosImageSize* size)](#oh_image_size) | Obtains OhosImageSize of an ImageNative object. |
| [int32_t OH_Image_Format(const ImageNative* native, int32_t* format)](#oh_image_format) | Obtains the format of an ImageNative object. |
| [int32_t OH_Image_GetComponent(const ImageNative* native, int32_t componentType, struct OhosImageComponent* componentNative)](#oh_image_getcomponent) | Obtains OhosImageComponent of an ImageNative object. |
| [int32_t OH_Image_Release(ImageNative* native)](#oh_image_release) | Releases an ImageNative object. This function is not used to release an Image object at the JavaScript native API. It is used to release an ImageNative object parsed by calling [OH_Image_InitImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-h#oh_image_initimagenative). |

#### Enum Description

#### Image Formats

```
enum anonymous enum
```

**Description**

Enumerates the image formats.

**Since**: 10

| Enum Item | Description |
| --- | --- |
| OHOS_IMAGE_FORMAT_YCBCR_422_SP = 1000 | YCbCr422 semi-planar format. |
| OHOS_IMAGE_FORMAT_JPEG = 2000 | JPEG encoding format. |

#### Image Color Channel Types

```
enum anonymous enum
```

**Description**

Enumerates the image color channel types.

**Since**: 10

| Enum Item | Description |
| --- | --- |
| OHOS_IMAGE_COMPONENT_FORMAT_YUV_Y = 1 | Luminance information. |
| OHOS_IMAGE_COMPONENT_FORMAT_YUV_U = 2 | Chrominance information. |
| OHOS_IMAGE_COMPONENT_FORMAT_YUV_V = 3 | Chrominance difference information. |
| OHOS_IMAGE_COMPONENT_FORMAT_JPEG = 4 | JPEG. |

#### Function Description

#### OH_Image_InitImageNative()

```
ImageNative* OH_Image_InitImageNative(napi_env env, napi_value source)
```

**Description**

Parses the native ImageNative object from the input JavaScript Native API image object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| napi_env env | Pointer to the JNI environment. |
| napi_value source | JavaScript Native API image object. |

**Returns**

| Type | Description |
| --- | --- |
| [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* | Pointer to the ImageNative object. If the operation fails, a null pointer is returned. |

**See also**

[OH_Image_Release](#oh_image_release)

#### OH_Image_ClipRect()

```
int32_t OH_Image_ClipRect(const ImageNative* native, struct OhosImageRect* rect)
```

**Description**

Obtains OhosImageRect of a native ImageNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* native | Pointer to an ImageNative object. |
| struct [OhosImageRect](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagerect)* rect | Pointer to the OhosImageRect object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_SURFACE_GET_PARAMETER_FAILED**: Obtaining parameters from the surface fails. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_Image_Size()

```
int32_t OH_Image_Size(const ImageNative* native, struct OhosImageSize* size)
```

**Description**

Obtains OhosImageSize of an ImageNative object.

If the ImageNative object stores the camera preview stream data (YUV image data), the width and height in **OhosImageSize** obtained correspond to those of the YUV image. If the ImageNative object stores the camera photo stream data (JPEG image data, which is already encoded), the width in **OhosImageSize** obtained is the JPEG data size, and the height is 1.

The type of data stored in the ImageNative object depends on whether the application passes the surface ID in the receiver to a previewOutput or captureOutput object of the camera. For details about the best practices of camera preview and photo capture, see [Secondary Processing of Preview Streams (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-preview-imagereceiver) and [Photo Capture (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-camera-shooting).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* native | Pointer to an ImageNative object. |
| struct [OhosImageSize](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagesize)* size | Pointer to the OhosImageSize object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_SURFACE_GET_PARAMETER_FAILED**: Obtaining parameters from the surface fails. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_Image_Format()

```
int32_t OH_Image_Format(const ImageNative* native, int32_t* format)
```

**Description**

Obtains the format of an ImageNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* native | Pointer to an ImageNative object. |
| int32_t* format | Pointer to the image format obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_SURFACE_GET_PARAMETER_FAILED**: Obtaining parameters from the surface fails. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_Image_GetComponent()

```
int32_t OH_Image_GetComponent(const ImageNative* native, int32_t componentType, struct OhosImageComponent* componentNative)
```

**Description**

Obtains OhosImageComponent of an ImageNative object.

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| const [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* native | Pointer to an ImageNative object. |
| int32_t componentType | Type of the component. |
| struct [OhosImageComponent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-ohosimagecomponent)* componentNative | Pointer to the OhosImageComponent object obtained. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_SURFACE_GET_PARAMETER_FAILED**: Obtaining parameters from the surface fails. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. |

#### OH_Image_Release()

```
int32_t OH_Image_Release(ImageNative* native)
```

**Description**

Releases an ImageNative object.

This function is not used to release an Image object at the JavaScript native API. It is used to release an ImageNative object parsed by calling [OH_Image_InitImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-h#oh_image_initimagenative).

**Since**: 10

**Parameters**

| Name | Description |
| --- | --- |
| [ImageNative](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-imagenative-)* native | Pointer to an ImageNative object. |

**Returns**

| Type | Description |
| --- | --- |
| int32_t | Result code defined in [IRNdkErrCode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-image-mdk-common-h#irndkerrcode): **IMAGE_RESULT_SUCCESS**: The operation is successful. **IMAGE_RESULT_JNI_ENV_ABNORMAL**: The JNI environment is abnormal. **IMAGE_RESULT_INVALID_PARAMETER**: A parameter is invalid. **IMAGE_RESULT_BAD_PARAMETER**: A parameter is incorrect. |

**Reference**

[OH_Image_InitImageNative](#oh_image_initimagenative)
